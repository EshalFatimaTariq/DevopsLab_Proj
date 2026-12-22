"""
FastAPI ML Service for Academic Productivity Prediction & XAI (SHAP + LIME).
Student Roll Number: 232033
"""
import json
from pathlib import Path
from typing import Any, Dict, List

import joblib
import numpy as np
import pandas as pd
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

import feature_engineering  # noqa: F401 - required for joblib deserialization

app = FastAPI(
    title="Academic Productivity Prediction & XAI API",
    description="Explainable ML Framework using Digital Distraction and Behavioral Feature Engineering (Roll No: 232033)",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

MODELS_DIR = Path("models")
RF_MODEL_PATH = MODELS_DIR / "student_productivity_rf_model.joblib"
PREP_PIPELINE_PATH = MODELS_DIR / "student_productivity_pipeline.joblib"
REPORT_PATH = Path("/dataset/preprocessing_report.json")
if not REPORT_PATH.exists():
    REPORT_PATH = Path("../dataset/preprocessing_report.json")

rf_model = joblib.load(RF_MODEL_PATH) if RF_MODEL_PATH.exists() else None
prep_pipeline = joblib.load(PREP_PIPELINE_PATH) if PREP_PIPELINE_PATH.exists() else None


class StudentSurveyInput(BaseModel):
    AgeGroup: str
    Gender: str
    SocialMediaHours: str
    UsageDuringStudy: str
    FocusReduction: str
    Procrastination: str
    CheckingDuringStudy: str
    CourseworkDistraction: str
    TimeManagementDifficulty: str
    NotificationDisruption: str
    Multitasking: str
    TimeLost: str
    StudyDelay: str
    UsageLimitation: str
    AcademicImpact: str = "Sometimes"
    ProductivityWithoutSM: str
    MostUsedPlatform: str
    BreakFrequency: str


def _get_feature_names() -> List[str]:
    if rf_model is None:
        return []
    try:
        preprocessor = rf_model.named_steps["preprocessor"]
        return list(preprocessor.get_feature_names_out())
    except Exception:
        return []


def _extract_behavioral_indices(df: pd.DataFrame) -> Dict[str, float]:
    fe = feature_engineering.StudentBehavioralFeatureEngineer(
        drop_academic_impact=True, drop_redundant=True
    )
    transformed = fe.transform(df)
    keys = [
        "Digital_Distraction_Index",
        "Study_Focus_Score",
        "Academic_Procrastination_Index",
        "Time_Management_Score",
        "Digital_Dependency_Score",
        "SelfControl_Gap",
        "TimeLoss_to_Break_Ratio",
        "Multitask_x_Notifications",
        "High_SM_Usage_Flag",
    ]
    return {k: round(float(transformed[k].iloc[0]), 4) for k in keys if k in transformed.columns}


@app.get("/health")
def health() -> Dict[str, Any]:
    return {
        "status": "healthy",
        "service": "ml-service",
        "student_roll": "232033",
        "model_loaded": rf_model is not None,
        "preprocessing_pipeline_loaded": prep_pipeline is not None,
    }


@app.get("/model-info")
def model_info() -> Dict[str, Any]:
    report: Dict[str, Any] = {}
    if REPORT_PATH.exists():
        with open(REPORT_PATH, "r", encoding="utf-8") as f:
            report = json.load(f)
    return {
        "model_type": "RandomForestClassifier",
        "version": "1.0.0",
        "student_roll": "232033",
        "classes": [str(c) for c in rf_model.classes_] if rf_model is not None else [],
        "feature_count": len(_get_feature_names()),
        "preprocessing_report": report,
    }


@app.post("/predict")
def predict(payload: StudentSurveyInput) -> Dict[str, Any]:
    if rf_model is None:
        raise HTTPException(status_code=503, detail="Trained model artifact not found. Run train.py first.")
    df = pd.DataFrame([payload.model_dump()])
    prediction = str(rf_model.predict(df)[0])
    probabilities = rf_model.predict_proba(df)[0]
    classes = [str(c) for c in rf_model.classes_]
    prob_map = {cls: round(float(p), 4) for cls, p in zip(classes, probabilities)}
    behavioral_indices = _extract_behavioral_indices(df)
    return {
        "prediction": prediction,
        "confidence": round(float(np.max(probabilities)), 4),
        "probabilities": prob_map,
        "behavioral_indices": behavioral_indices,
    }


@app.post("/explain")
def explain(payload: StudentSurveyInput) -> Dict[str, Any]:
    if rf_model is None:
        raise HTTPException(status_code=503, detail="Trained model artifact not found. Run train.py first.")
    df = pd.DataFrame([payload.model_dump()])
    fe = rf_model.named_steps["feature_engineering"]
    preprocessor = rf_model.named_steps["preprocessor"]
    clf = rf_model.named_steps["classifier"]

    X_fe = fe.transform(df)
    X_proc = preprocessor.transform(X_fe)
    feature_names = _get_feature_names()
    pred_class = str(rf_model.predict(df)[0])
    pred_idx = list(rf_model.classes_).index(pred_class)

    # Global Random Forest feature importance
    importances = clf.feature_importances_
    top_global = sorted(
        [{"feature": f, "importance": round(float(imp), 4)} for f, imp in zip(feature_names, importances)],
        key=lambda x: x["importance"],
        reverse=True,
    )[:12]

    # SHAP explanation (TreeExplainer)
    shap_contributions: List[Dict[str, Any]] = []
    try:
        import shap
        explainer = shap.TreeExplainer(clf)
        shap_vals = explainer.shap_values(X_proc)
        if isinstance(shap_vals, list):
            vals = shap_vals[pred_idx][0]
        else:
            vals = shap_vals[0, :, pred_idx] if shap_vals.ndim == 3 else shap_vals[0]
        shap_contributions = sorted(
            [{"feature": f, "contribution": round(float(v), 4)} for f, v in zip(feature_names, vals)],
            key=lambda x: abs(x["contribution"]),
            reverse=True,
        )[:10]
    except Exception as exc:
        shap_contributions = [{"feature": "shap_fallback", "contribution": 0.0, "note": str(exc)}]

    # LIME-style local perturbation explanation
    lime_contributions: List[Dict[str, Any]] = []
    try:
        rng = np.random.default_rng(42)
        base_prob = float(clf.predict_proba(X_proc)[0, pred_idx])
        perturb_scores = []
        for idx, fname in enumerate(feature_names):
            x_pert = X_proc.copy()
            x_pert[0, idx] = x_pert[0, idx] + rng.normal(0, 0.5)
            new_prob = float(clf.predict_proba(x_pert)[0, pred_idx])
            perturb_scores.append((fname, round(base_prob - new_prob, 4)))
        lime_contributions = [
            {"feature": f, "weight": w}
            for f, w in sorted(perturb_scores, key=lambda x: abs(x[1]), reverse=True)[:10]
        ]
    except Exception as exc:
        lime_contributions = [{"feature": "lime_fallback", "weight": 0.0, "note": str(exc)}]

    return {
        "prediction": pred_class,
        "behavioral_indices": _extract_behavioral_indices(df),
        "shap": shap_contributions,
        "lime": lime_contributions,
        "feature_importance": top_global,
    }


@app.post("/transform")
def transform_record(payload: StudentSurveyInput) -> Dict[str, Any]:
    if prep_pipeline is None:
        raise HTTPException(status_code=503, detail="Preprocessing pipeline not loaded.")
    df = pd.DataFrame([payload.model_dump()])
    features = prep_pipeline.transform(df)
    return {
        "feature_count": int(features.shape[1]),
        "transformed_features": features[0].tolist(),
    }
