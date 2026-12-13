
import pandas as pd


# Detect missing values
def check_missing_values(df):
    return df.isnull().sum()


# Calculate missing value percentage
def check_missing_percentage(df):
    return (df.isnull().sum() / len(df)) * 100


# Detect duplicate records
def check_duplicates(df):
    return df.duplicated().sum()


# Detect outliers using IQR
def detect_outliers(df, column):
    Q1 = df[column].quantile(0.25)
    Q3 = df[column].quantile(0.75)

    IQR = Q3 - Q1

    lower = Q1 - 1.5 * IQR
    upper = Q3 + 1.5 * IQR

    return df[
        (df[column] < lower) |
        (df[column] > upper)
    ]


# Generate automated data quality report
def generate_quality_report(df):

    report = pd.DataFrame({
        "Data_Type": df.dtypes.astype(str),
        "Total_Records": len(df),
        "Missing_Values": check_missing_values(df),
        "Missing_Percentage": check_missing_percentage(df),
        "Unique_Values": df.nunique(),
        "Completeness": 100 - check_missing_percentage(df)
    })

    return report.round(2)
