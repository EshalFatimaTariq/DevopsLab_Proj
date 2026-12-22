<?php
declare(strict_types=1);

namespace App\Services;

final class Validator
{
    /**
     * @param array<string, mixed> $input
     * @return array<int, string>
     */
    public static function validateSurvey(array $input): array
    {
        $required = [
            'AgeGroup', 'Gender', 'SocialMediaHours', 'UsageDuringStudy',
            'FocusReduction', 'Procrastination', 'CheckingDuringStudy',
            'CourseworkDistraction', 'TimeManagementDifficulty',
            'NotificationDisruption', 'Multitasking', 'TimeLost',
            'StudyDelay', 'UsageLimitation', 'ProductivityWithoutSM',
            'MostUsedPlatform', 'BreakFrequency',
        ];
        $errors = [];
        foreach ($required as $field) {
            if (!isset($input[$field]) || trim((string)$input[$field]) === '') {
                $errors[] = "Missing required field: {$field}";
            }
        }
        return $errors;
    }

    public static function validateEmail(string $email): bool
    {
        return filter_var($email, FILTER_VALIDATE_EMAIL) !== false;
    }
}
