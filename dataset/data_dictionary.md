# Data Dictionary — Social Media Impact on Students

Source: [Mendeley Data zv45t3hx2r/1](https://data.mendeley.com/datasets/zv45t3hx2r/1)

- **Raw Shape:** 1,501 rows x 19 columns
- **Deduplicated Shape:** 371 unique rows x 19 columns (1,130 exact duplicates removed)
- **Corrupted Q15 Fixed:** 6 rows replaced with `NaN` in `UsageLimitation`
- **Target Variable:** `ProductivityImpact` (`Not at all`, `Slightly`, `Moderately`, `Significantly`)
- **Dropped Leaky Feature:** `AcademicImpact`
- **Engineered Behavioral Features:**
  - `Digital_Distraction_Index`
  - `Study_Focus_Score`
  - `Academic_Procrastination_Index`
  - `Time_Management_Score`
  - `Digital_Dependency_Score`
  - `Multitask_x_Notifications`
  - `SelfControl_Gap`
  - `TimeLoss_to_Break_Ratio`
  - `High_SM_Usage_Flag`
