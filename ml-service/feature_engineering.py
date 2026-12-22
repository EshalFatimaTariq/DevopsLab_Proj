import numpy as np
import pandas as pd
from sklearn.base import BaseEstimator, TransformerMixin


class StudentBehavioralFeatureEngineer(BaseEstimator, TransformerMixin):
    """Reusable, leakage-free transformer for Colab training and FastAPI serving."""

    def __init__(self, drop_academic_impact=True, drop_redundant=True):
        self.drop_academic_impact = drop_academic_impact
        self.drop_redundant = drop_redundant
        self.age_map_ = {"Below 18": 1, "18–24": 2, "25–34": 3}
        self.hours_map_ = {"Less than 1 hour": 1, "1–3 hours": 2, "More than 3 hours": 3}
        self.freq_map_ = {"Rarely": 1, "Sometimes": 2, "Often": 3, "Always": 4}
        self.impact_map_ = {"Not at all": 0, "Slightly": 1, "Moderately": 2, "Significantly": 3}
        self.invalid_q15_ = (
            "Q15. How often do you try to limit social media usage during study sessions?"
        )
        self.freq_cols_ = [
            "UsageDuringStudy", "Procrastination", "CheckingDuringStudy",
            "NotificationDisruption", "Multitasking", "TimeLost",
            "StudyDelay", "UsageLimitation", "AcademicImpact", "BreakFrequency",
        ]
        self.impact_cols_ = [
            "FocusReduction", "CourseworkDistraction",
            "TimeManagementDifficulty", "ProductivityWithoutSM",
        ]
        # Removed after |r| >= 0.85 collinearity audit on deduplicated data
        self.redundant_cols_ = [
            "Academic_Risk_Composite",
            "Distraction_x_Procrastination",
            "Distraction_x_TimeLoss",
            "SM_Usage_Intensity",
            "Focus_to_Hours_Ratio",
        ]

    def fit(self, X, y=None):
        return self

    def transform(self, X):
        d = X.copy()
        if not isinstance(d, pd.DataFrame):
            d = pd.DataFrame(d)

        # Clean whitespace and corrupted Q15 text
        for col in d.select_dtypes(include="object").columns:
            d[col] = d[col].astype(str).str.strip().replace({"nan": np.nan, "None": np.nan})
        if "UsageLimitation" in d.columns:
            d["UsageLimitation"] = d["UsageLimitation"].replace(self.invalid_q15_, np.nan)

        out = pd.DataFrame(index=d.index)
        out["AgeGroup_ord"] = d["AgeGroup"].map(self.age_map_)
        out["SocialMediaHours_ord"] = d["SocialMediaHours"].map(self.hours_map_)

        for c in self.freq_cols_:
            if c == "AcademicImpact" and self.drop_academic_impact:
                continue
            out[f"{c}_ord"] = d[c].map(self.freq_map_)

        for c in self.impact_cols_:
            out[f"{c}_ord"] = d[c].map(self.impact_map_)

        out["Gender"] = d["Gender"]
        out["MostUsedPlatform"] = d["MostUsedPlatform"]

        # Safe temporary fill for composite arithmetic (final imputation happens in ColumnTransformer)
        num_tmp = out.select_dtypes(include=[np.number]).fillna(
            out.select_dtypes(include=[np.number]).median()
        )
        if num_tmp.isnull().any().any():
            num_tmp = num_tmp.fillna(0)

        # Research-based behavioral indices (NO target leakage)
        out["Digital_Distraction_Index"] = (
            (num_tmp["UsageDuringStudy_ord"] - 1) / 3.0
            + (num_tmp["CheckingDuringStudy_ord"] - 1) / 3.0
            + (num_tmp["NotificationDisruption_ord"] - 1) / 3.0
            + (num_tmp["CourseworkDistraction_ord"] / 3.0)
        ) / 4.0

        out["SM_Usage_Intensity"] = num_tmp["SocialMediaHours_ord"] * num_tmp["UsageDuringStudy_ord"]

        out["Study_Focus_Score"] = 1.0 - (
            (num_tmp["FocusReduction_ord"] / 3.0)
            + ((num_tmp["Multitasking_ord"] - 1) / 3.0)
        ) / 2.0

        out["Academic_Procrastination_Index"] = (
            num_tmp["Procrastination_ord"]
            + num_tmp["StudyDelay_ord"]
            + num_tmp["TimeLost_ord"]
        ) / 3.0

        out["Time_Management_Score"] = (
            (3.0 - num_tmp["TimeManagementDifficulty_ord"]) / 3.0
            + (num_tmp["UsageLimitation_ord"] - 1.0) / 3.0
        ) / 2.0

        out["Digital_Dependency_Score"] = (
            (num_tmp["SocialMediaHours_ord"] - 1.0) / 2.0
            + (num_tmp["CheckingDuringStudy_ord"] - 1.0) / 3.0
            + (num_tmp["NotificationDisruption_ord"] - 1.0) / 3.0
            + (num_tmp["ProductivityWithoutSM_ord"] / 3.0)
        ) / 4.0

        out["Distraction_x_Procrastination"] = (
            out["Digital_Distraction_Index"] * out["Academic_Procrastination_Index"]
        )
        out["Multitask_x_Notifications"] = (
            num_tmp["Multitasking_ord"] * num_tmp["NotificationDisruption_ord"]
        )
        out["Focus_to_Hours_Ratio"] = out["Study_Focus_Score"] / (
            num_tmp["SocialMediaHours_ord"] + 0.5
        )
        out["SelfControl_Gap"] = num_tmp["UsageDuringStudy_ord"] - num_tmp["UsageLimitation_ord"]
        out["TimeLoss_to_Break_Ratio"] = num_tmp["TimeLost_ord"] / (
            num_tmp["BreakFrequency_ord"] + 0.5
        )
        out["Distraction_x_TimeLoss"] = out["Digital_Distraction_Index"] * num_tmp["TimeLost_ord"]
        out["Academic_Risk_Composite"] = (
            out["Digital_Distraction_Index"]
            + out["Academic_Procrastination_Index"] / 4.0
            + out["Digital_Dependency_Score"]
        ) / 3.0
        out["High_SM_Usage_Flag"] = (num_tmp["SocialMediaHours_ord"] == 3).astype(int)

        if self.drop_redundant:
            to_drop = [c for c in self.redundant_cols_ if c in out.columns]
            out = out.drop(columns=to_drop)

        return out
