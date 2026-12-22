<?php
declare(strict_types=1);

namespace App\Services;

final class MlClient
{
    private string $baseUrl;

    public function __construct(?string $baseUrl = null)
    {
        $this->baseUrl = rtrim($baseUrl ?? (getenv('ML_SERVICE_URL') ?: 'http://ml-service:8000'), '/');
    }

    /**
     * @param array<string, mixed> $payload
     * @return array<string, mixed>
     */
    public function predict(array $payload): array
    {
        return $this->post('/predict', $payload);
    }

    /**
     * @param array<string, mixed> $payload
     * @return array<string, mixed>
     */
    public function explain(array $payload): array
    {
        return $this->post('/explain', $payload);
    }

    /**
     * @return array<string, mixed>
     */
    public function modelInfo(): array
    {
        return $this->get('/model-info');
    }

    /**
     * @param array<string, mixed> $payload
     * @return array<string, mixed>
     */
    private function post(string $path, array $payload): array
    {
        $ch = curl_init($this->baseUrl . $path);
        curl_setopt_array($ch, [
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_POST => true,
            CURLOPT_HTTPHEADER => ['Content-Type: application/json'],
            CURLOPT_POSTFIELDS => json_encode($payload),
            CURLOPT_TIMEOUT => 20,
        ]);
        $raw = curl_exec($ch);
        $code = curl_getinfo($ch, CURLINFO_HTTP_CODE);
        $err = curl_error($ch);
        curl_close($ch);

        if ($raw === false || $code >= 400) {
            throw new \RuntimeException("ML Service error ({$code}): {$err} {$raw}");
        }
        /** @var array<string, mixed> $decoded */
        $decoded = json_decode((string)$raw, true) ?? [];
        return $decoded;
    }

    /**
     * @return array<string, mixed>
     */
    private function get(string $path): array
    {
        $ch = curl_init($this->baseUrl . $path);
        curl_setopt_array($ch, [
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_TIMEOUT => 10,
        ]);
        $raw = curl_exec($ch);
        $code = curl_getinfo($ch, CURLINFO_HTTP_CODE);
        curl_close($ch);
        if ($raw === false || $code >= 400) {
            throw new \RuntimeException("ML Service GET {$path} failed ({$code})");
        }
        /** @var array<string, mixed> $decoded */
        $decoded = json_decode((string)$raw, true) ?? [];
        return $decoded;
    }
}
