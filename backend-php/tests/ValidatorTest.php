<?php
declare(strict_types=1);

namespace Tests;

use App\Services\Validator;
use PHPUnit\Framework\TestCase;

final class ValidatorTest extends TestCase
{
    public function testValidEmail(): void
    {
        $this->assertTrue(Validator::validateEmail('student232033@au.edu.pk'));
        $this->assertFalse(Validator::validateEmail('not-an-email'));
    }

    public function testSurveyValidationMissingFields(): void
    {
        $errors = Validator::validateSurvey(['AgeGroup' => '18–24']);
        $this->assertNotEmpty($errors);
        $this->assertContains('Missing required field: Gender', $errors);
    }
}
