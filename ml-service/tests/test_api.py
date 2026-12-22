from fastapi.testclient import TestClient
from app import app

client = TestClient(app)

SAMPLE_SURVEY = {
    "AgeGroup": "18–24",
    "Gender": "Female",
    "SocialMediaHours": "1–3 hours",
    "UsageDuringStudy": "Sometimes",
    "FocusReduction": "Moderately",
    "Procrastination": "Sometimes",
    "CheckingDuringStudy": "Often",
    "CourseworkDistraction": "Moderately",
    "TimeManagementDifficulty": "Moderately",
    "NotificationDisruption": "Sometimes",
    "Multitasking": "Often",
    "TimeLost": "Often",
    "StudyDelay": "Sometimes",
    "UsageLimitation": "Often",
    "AcademicImpact": "Often",
    "ProductivityWithoutSM": "Moderately",
    "MostUsedPlatform": "Instagram",
    "BreakFrequency": "Sometimes",
}


def test_health_endpoint():
    res = client.get("/health")
    assert res.status_code == 200
    data = res.json()
    assert data["status"] == "healthy"
    assert data["student_roll"] == "232033"


def test_model_info_endpoint():
    res = client.get("/model-info")
    assert res.status_code == 200
    assert res.json()["model_type"] == "RandomForestClassifier"


def test_transform_endpoint():
    res = client.post("/transform", json=SAMPLE_SURVEY)
    assert res.status_code in (200, 503)
