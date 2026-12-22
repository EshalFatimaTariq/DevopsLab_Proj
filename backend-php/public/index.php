<?php
declare(strict_types=1);

require_once __DIR__ . '/../vendor/autoload.php';

use App\Database\Connection;
use App\Services\MlClient;
use App\Services\Validator;

header('Content-Type: application/json');
header('Access-Control-Allow-Origin: *');
header('Access-Control-Allow-Methods: GET, POST, PUT, DELETE, OPTIONS');
header('Access-Control-Allow-Headers: Content-Type, Authorization');

if ($_SERVER['REQUEST_METHOD'] === 'OPTIONS') {
    http_response_code(204);
    exit;
}

$method = $_SERVER['REQUEST_METHOD'];
$path = parse_url($_SERVER['REQUEST_URI'], PHP_URL_PATH) ?: '/';
$body = json_decode(file_get_contents('php://input') ?: '{}', true) ?? [];

function respond(int $status, array $data): void
{
    http_response_code($status);
    echo json_encode($data);
    exit;
}

function getBearerToken(): ?string
{
    $hdr = $_SERVER['HTTP_AUTHORIZATION'] ?? '';
    if (preg_match('/Bearer\s+(\S+)/', $hdr, $m)) {
        return $m[1];
    }
    return null;
}

function requireAuth(PDO $pdo): int
{
    $token = getBearerToken();
    if (!$token) {
        respond(401, ['error' => 'Unauthorized: missing Bearer token']);
    }
    $stmt = $pdo->prepare('SELECT user_id FROM auth_tokens WHERE token = :t AND expires_at > NOW()');
    $stmt->execute(['t' => $token]);
    $row = $stmt->fetch();
    if (!$row) {
        respond(401, ['error' => 'Unauthorized: invalid or expired token']);
    }
    return (int)$row['user_id'];
}

if ($path === '/api/health' && $method === 'GET') {
    respond(200, [
        'status' => 'healthy',
        'service' => 'backend-php',
        'php_version' => PHP_VERSION,
        'student_roll' => '232033',
    ]);
}

if ($path === '/api/model-info' && $method === 'GET') {
    try {
        $ml = new MlClient();
        respond(200, $ml->modelInfo());
    } catch (Throwable $e) {
        respond(502, ['error' => 'Failed to reach ML service', 'detail' => $e->getMessage()]);
    }
}

$pdo = Connection::get();

if ($path === '/api/auth/register' && $method === 'POST') {
    $name = trim((string)($body['name'] ?? ''));
    $email = strtolower(trim((string)($body['email'] ?? '')));
    $password = (string)($body['password'] ?? '');

    if ($name === '' || !Validator::validateEmail($email) || strlen($password) < 8) {
        respond(422, ['error' => 'Invalid name, email, or password (min 8 chars).']);
    }

    $hash = password_hash($password, PASSWORD_BCRYPT);
    try {
        $stmt = $pdo->prepare('INSERT INTO users (name, email, password_hash) VALUES (:n, :e, :p) RETURNING id, name, email, role');
        $stmt->execute(['n' => $name, 'e' => $email, 'p' => $hash]);
        $user = $stmt->fetch();
        respond(201, ['message' => 'Registration successful', 'user' => $user]);
    } catch (PDOException $e) {
        respond(409, ['error' => 'Email already registered']);
    }
}

if ($path === '/api/auth/login' && $method === 'POST') {
    $email = strtolower(trim((string)($body['email'] ?? '')));
    $password = (string)($body['password'] ?? '');
    $stmt = $pdo->prepare('SELECT id, name, email, password_hash, role FROM users WHERE email = :e');
    $stmt->execute(['e' => $email]);
    $user = $stmt->fetch();
    if (!$user || !password_verify($password, $user['password_hash'])) {
        respond(401, ['error' => 'Invalid credentials']);
    }
    $token = bin2hex(random_bytes(32));
    $ins = $pdo->prepare("INSERT INTO auth_tokens (user_id, token, expires_at) VALUES (:u, :t, NOW() + INTERVAL '24 hours')");
    $ins->execute(['u' => $user['id'], 't' => $token]);
    unset($user['password_hash']);
    respond(200, ['token' => $token, 'user' => $user]);
}

if ($path === '/api/auth/logout' && $method === 'POST') {
    $token = getBearerToken();
    if ($token) {
        $stmt = $pdo->prepare('DELETE FROM auth_tokens WHERE token = :t');
        $stmt->execute(['t' => $token]);
    }
    respond(200, ['message' => 'Logged out']);
}

if ($path === '/api/predict' && $method === 'POST') {
    $userId = requireAuth($pdo);
    $errors = Validator::validateSurvey($body);
    if ($errors) {
        respond(422, ['errors' => $errors]);
    }
    $ml = new MlClient();
    $pred = $ml->predict($body);
    $expl = $ml->explain($body);

    $sStmt = $pdo->prepare('
        INSERT INTO survey_responses (
            user_id, age_group, gender, social_media_hours, usage_during_study,
            focus_reduction, procrastination, checking_during_study, coursework_distraction,
            time_management_difficulty, notification_disruption, multitasking, time_lost,
            study_delay, usage_limitation, academic_impact, productivity_without_sm,
            most_used_platform, break_frequency
        ) VALUES (
            :uid, :ag, :g, :smh, :uds, :fr, :p, :cds, :cd, :tmd, :nd, :mt, :tl, :sd, :ul, :ai, :pws, :mup, :bf
        ) RETURNING id
    ');
    $sStmt->execute([
        'uid' => $userId,
        'ag' => $body['AgeGroup'], 'g' => $body['Gender'],
        'smh' => $body['SocialMediaHours'], 'uds' => $body['UsageDuringStudy'],
        'fr' => $body['FocusReduction'], 'p' => $body['Procrastination'],
        'cds' => $body['CheckingDuringStudy'], 'cd' => $body['CourseworkDistraction'],
        'tmd' => $body['TimeManagementDifficulty'], 'nd' => $body['NotificationDisruption'],
        'mt' => $body['Multitasking'], 'tl' => $body['TimeLost'],
        'sd' => $body['StudyDelay'], 'ul' => $body['UsageLimitation'],
        'ai' => $body['AcademicImpact'] ?? 'Sometimes',
        'pws' => $body['ProductivityWithoutSM'], 'mup' => $body['MostUsedPlatform'],
        'bf' => $body['BreakFrequency'],
    ]);
    $surveyId = (int)$sStmt->fetchColumn();

    $pStmt = $pdo->prepare('
        INSERT INTO predictions (
            user_id, survey_id, predicted_label, confidence, probabilities_json,
            behavioral_indices_json, explanations_json
        ) VALUES (:uid, :sid, :lbl, :conf, :probs, :bi, :expl) RETURNING id
    ');
    $pStmt->execute([
        'uid' => $userId,
        'sid' => $surveyId,
        'lbl' => $pred['prediction'],
        'conf' => $pred['confidence'],
        'probs' => json_encode($pred['probabilities']),
        'bi' => json_encode($pred['behavioral_indices']),
        'expl' => json_encode($expl),
    ]);
    $predictionId = (int)$pStmt->fetchColumn();

    $hStmt = $pdo->prepare("INSERT INTO prediction_history (user_id, prediction_id, action) VALUES (:uid, :pid, 'CREATED')");
    $hStmt->execute(['uid' => $userId, 'pid' => $predictionId]);

    respond(201, [
        'prediction_id' => $predictionId,
        'prediction' => $pred,
        'explanations' => $expl,
    ]);
}

if ($path === '/api/predictions/history' && $method === 'GET') {
    $userId = requireAuth($pdo);
    $stmt = $pdo->prepare('
        SELECT p.id, p.predicted_label, p.confidence, p.probabilities_json,
               p.behavioral_indices_json, p.explanations_json, p.created_at,
               s.social_media_hours, s.most_used_platform, s.age_group
        FROM predictions p
        JOIN survey_responses s ON s.id = p.survey_id
        WHERE p.user_id = :uid
        ORDER BY p.created_at DESC
    ');
    $stmt->execute(['uid' => $userId]);
    respond(200, ['history' => $stmt->fetchAll()]);
}

respond(404, ['error' => 'Route not found', 'path' => $path]);
