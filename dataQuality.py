
import pandas as pd
import numpy as np

from dataQualityFramework import (
    check_missing_values,
    check_missing_percentage,
    check_duplicates,
    detect_outliers,
    generate_quality_report
)

# 1. Create dataset
data = {
    "Test_ID": [1, 2, 3, 4, 5, 5],
    "Execution_Time": [12, 15, np.nan, 18, 500, 500],
    "Memory_Usage": [120, 150, 130, np.nan, 140, 140],
    "Result": ["Pass", "Fail", "Pass", "Fail", "Pass", "Pass"]
}

df = pd.DataFrame(data)

print("\nOriginal Dataset:")
print(df)

# 2. Generate original data quality report
original_report = generate_quality_report(df)

print("\nOriginal Data Quality Report:")
print(original_report.to_string())

# 3. Detect missing values
print("\nMissing Values:")
print(check_missing_values(df))

print("\nMissing Value Percentage:")
print(check_missing_percentage(df).round(2))

# 4. Detect duplicates
print("\nNumber of Duplicate Records:")
print(check_duplicates(df))

print("\nDuplicate Records:")
print(df[df.duplicated()])

# 5. Remove duplicates
df = df.drop_duplicates().copy()

# 6. Handle missing values using median imputation
df["Execution_Time"] = df["Execution_Time"].fillna(
    df["Execution_Time"].median()
)

df["Memory_Usage"] = df["Memory_Usage"].fillna(
    df["Memory_Usage"].median()
)

print("\nDataset After Cleaning:")
print(df)

print("\nRemaining Missing Values:")
print(check_missing_values(df))

# 7. Detect outliers
print("\nExecution Time Outliers:")
print(detect_outliers(df, "Execution_Time"))

print("\nMemory Usage Outliers:")
print(detect_outliers(df, "Memory_Usage"))

# 8. Validate business rules
invalid_records = df[
    (df["Test_ID"] <= 0) |
    (df["Test_ID"].duplicated(keep=False)) |
    (df["Execution_Time"] <= 0) |
    (df["Memory_Usage"] <= 0) |
    (~df["Result"].isin(["Pass", "Fail"])) |
    (df.isnull().any(axis=1))
]

print("\nInvalid Records:")
print(invalid_records)

print("\nNumber of Invalid Records:")
print(len(invalid_records))

# 9. Generate cleaned data quality report
cleaned_report = generate_quality_report(df)

print("\nCleaned Data Quality Report:")
print(cleaned_report.to_string())

# 10. Export reports to CSV
original_report.to_csv("original_quality_report.csv")

cleaned_report.to_csv("cleaned_quality_report.csv")

df.to_csv("cleaned_dataset.csv", index=False)

# 11. Display final dataset
print("\nFinal Dataset:")
print(df)

print("\nReports exported successfully!")
