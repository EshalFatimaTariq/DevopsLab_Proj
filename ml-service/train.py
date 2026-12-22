"""
Training script extracted and productionized from devopslab.ipynb (Cells 1-7).
Student Roll Number: 232033
Research: An Explainable Machine Learning Framework for Academic Productivity Prediction
          Using Digital Distraction and Behavioral Feature Engineering.
"""
import json
from pathlib import Path
import joblib
import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestClassifier
from sklearn.impute import SimpleImputer
from sklearn.metrics import accuracy_score, classification_report, f1_score
from sklearn.model_selection import GroupShuffleSplit, train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

from feature_engineering import StudentBehavioralFeatureEngineer

RANDOM_STATE = 42
DATA_PATH = Path("../dataset/raw/Social_Media_Impact_OnStudents.csv")
if not DATA_PATH.exists():
    DATA_PATH = Path("dataset/raw/Social_Media_Impact_OnStudents.csv")

MODEL_DIR = Path("models")
MODEL_DIR.mkdir(parents=True, exist_ok=True)
REPORT_PATH = Path("../dataset/preprocessing_report.json")
if not REPORT_PATH.parent.exists():
    REPORT_PATH = Path("dataset/preprocessing_report.json")


def clean_dataframe(df_raw: pd.DataFrame) -> tuple[pd.DataFrame, int]:
    """Strip whitespace and fix corrupted Q15 question-text entries."""
    df = df_raw.copy()
    for col in df.select_dtypes(include="object").columns:
        df[col] = df[col].astype(str).str.strip().replace({"nan": np.nan, "None": np.nan})
    invalid_q15 = "Q15. How often do you try to limit social media usage during study sessions?"
    corrupted_count = int((df["UsageLimitation"] == invalid_q15).sum()) if "UsageLimitation" in df.columns else 0
    if "UsageLimitation" in df.columns:
        df["UsageLimitation"] = df["UsageLimitation"].replace(invalid_q15, np.nan)
    return df, corrupted_count


def build_preprocessor(sample_df: pd.DataFrame) -> ColumnTransformer:
    cat_cols = ["Gender", "MostUsedPlatform"]
    num_cols = [c for c in sample_df.columns if c not in cat_cols]
    return ColumnTransformer(
        transformers=[
            (
                "num",
                Pipeline([
                    ("imputer", SimpleImputer(strategy="median")),
                    ("scaler", StandardScaler()),
                ]),
                num_cols,
            ),
            (
                "cat",
                Pipeline([
                    ("imputer", SimpleImputer(strategy="most_frequent")),
                    ("onehot", OneHotEncoder(handle_unknown="ignore", sparse_output=False)),
                ]),
                cat_cols,
            ),
        ],
        remainder="drop",
    )


def main():
    df_raw = pd.read_csv(DATA_PATH)
    df_clean, corrupted_q15_fixed = clean_dataframe(df_raw)
    missing_usage_limitation = int(df_clean["UsageLimitation"].isna().sum())

    target_col = "ProductivityImpact"
    df_clean = df_clean.dropna(subset=[target_col]).copy()

    # Exact duplicate audit
    df_dedup = df_clean.drop_duplicates().reset_index(drop=True)
    duplicates_removed = len(df_clean) - len(df_dedup)

    # Leakage-free feature engineer
    fe = StudentBehavioralFeatureEngineer(drop_academic_impact=True, drop_redundant=True)
    X_sample = fe.transform(df_dedup.drop(columns=[target_col]))
    preprocessor = build_preprocessor(X_sample)

    full_pipeline = Pipeline([
        ("feature_engineering", fe),
        ("preprocessor", preprocessor),
        ("classifier", RandomForestClassifier(
            n_estimators=200,
            max_depth=None,
            min_samples_split=2,
            class_weight="balanced",
            random_state=RANDOM_STATE,
            n_jobs=-1,
        )),
    ])

    # 1. Original naive leaky split (for benchmark comparison)
    X_raw_feat = df_clean.drop(columns=[target_col])
    y_raw = df_clean[target_col]
    X_tr_l, X_te_l, y_tr_l, y_te_l = train_test_split(
        X_raw_feat, y_raw, test_size=0.2, random_state=RANDOM_STATE, stratify=y_raw
    )
    full_pipeline.fit(X_tr_l, y_tr_l)
    pred_l = full_pipeline.predict(X_te_l)
    naive_acc = round(float(accuracy_score(y_te_l, pred_l)), 4)
    naive_f1 = round(float(f1_score(y_te_l, pred_l, average="macro")), 4)

    # 2. Original data with GroupShuffleSplit (prevents duplicate leakage across splits)
    groups = df_clean.drop(columns=[target_col]).astype(str).agg("|".join, axis=1)
    gss = GroupShuffleSplit(n_splits=1, test_size=0.2, random_state=RANDOM_STATE)
    tr_idx, te_idx = next(gss.split(X_raw_feat, y_raw, groups=groups))
    full_pipeline.fit(X_raw_feat.iloc[tr_idx], y_raw.iloc[tr_idx])
    pred_g = full_pipeline.predict(X_raw_feat.iloc[te_idx])
    orig_gss_acc = round(float(accuracy_score(y_raw.iloc[te_idx], pred_g)), 4)
    orig_gss_f1 = round(float(f1_score(y_raw.iloc[te_idx], pred_g, average="macro")), 4)

    # 3. Deduplicated data with GroupShuffleSplit (primary production evaluation)
    X_dedup = df_dedup.drop(columns=[target_col])
    y_dedup = df_dedup[target_col]
    groups_d = X_dedup.astype(str).agg("|".join, axis=1)
    tr_d, te_d = next(gss.split(X_dedup, y_dedup, groups=groups_d))
    full_pipeline.fit(X_dedup.iloc[tr_d], y_dedup.iloc[tr_d])
    pred_d = full_pipeline.predict(X_dedup.iloc[te_d])
    dedup_gss_acc = round(float(accuracy_score(y_dedup.iloc[te_d], pred_d)), 4)
    dedup_gss_f1 = round(float(f1_score(y_dedup.iloc[te_d], pred_d, average="macro")), 4)

    # Refit final production model on full deduplicated dataset
    full_pipeline.fit(X_dedup, y_dedup)
    joblib.dump(full_pipeline, MODEL_DIR / "student_productivity_rf_model.joblib")

    # Save preprocessing-only pipeline as well for compatibility
    prep_only = Pipeline([
        ("feature_engineering", fe),
        ("preprocessor", preprocessor),
    ])
    prep_only.fit(X_dedup, y_dedup)
    joblib.dump(prep_only, MODEL_DIR / "student_productivity_pipeline.joblib")

    report = {
        "raw_shape": list(df_raw.shape),
        "deduplicated_shape": list(df_dedup.shape),
        "exact_duplicates_removed": int(duplicates_removed),
        "corrupted_q15_fixed": int(corrupted_q15_fixed),
        "missing_usage_limitation_after_fix": int(missing_usage_limitation),
        "academic_impact_dropped": True,
        "redundant_features_removed": fe.redundant_cols_,
        "final_export_shape": [int(df_dedup.shape[0]), int(X_sample.shape[1] + 1)],
        "evaluation_random_forest": {
            "original_naive_leaky": {"accuracy": naive_acc, "macro_f1": naive_f1},
            "original_group_shuffle_split": {"accuracy": orig_gss_acc, "macro_f1": orig_gss_f1},
            "deduplicated_group_shuffle_split": {"accuracy": dedup_gss_acc, "macro_f1": dedup_gss_f1},
        },
        "classes": [str(c) for c in full_pipeline.classes_],
        "classification_report_dedup_gss": classification_report(
            y_dedup.iloc[te_d], pred_d, output_dict=True, zero_division=0
        ),
    }

    with open(REPORT_PATH, "w", encoding="utf-8") as f:
        json.dump(report, f, indent=2)

    print("Training complete.")
    print(f"Naive Leaky RF:     Accuracy={naive_acc}, Macro-F1={naive_f1}")
    print(f"Original GSS RF:    Accuracy={orig_gss_acc}, Macro-F1={orig_gss_f1}")
    print(f"Deduplicated GSS RF: Accuracy={dedup_gss_acc}, Macro-F1={dedup_gss_f1}")
    print(f"Saved model to {MODEL_DIR / 'student_productivity_rf_model.joblib'}")


if __name__ == "__main__":
    main()
