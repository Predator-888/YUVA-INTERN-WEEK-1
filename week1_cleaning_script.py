"""
Week 1 HR Data Preparation — reproducible cleaning script
Dataset: simulated HR employee records created for this internship exercise.
Run: python week1_cleaning_script.py
Requires: pandas, numpy
"""
import pandas as pd
import numpy as np

# Load the raw source file created for the exercise.
raw = pd.read_csv("week1_hr_raw_simulated.csv")
df = raw.copy()

# Standardize headers and trim whitespace in categorical text fields.
df.columns = [c.strip() for c in df.columns]
for c in df.select_dtypes(include="object").columns:
    df[c] = df[c].astype("string").str.strip()

# Normalize known category spellings/case.
df["Department"] = df["Department"].replace({"sales": "Sales"})
df["BusinessTravel"] = df["BusinessTravel"].replace({"Travel Rarely": "Travel_Rarely"})
df["Gender"] = df["Gender"].str.title()
df = df.replace(r"^\\s*$", pd.NA, regex=True)

# Convert numeric fields; invalid strings become missing values for review.
categorical = ["Attrition","BusinessTravel","Department","EducationField",
               "Gender","JobRole","MaritalStatus","Over18","OverTime"]
numeric_cols = [c for c in df.columns if c not in categorical]
for c in numeric_cols:
    df[c] = pd.to_numeric(df[c], errors="coerce")

# Keep the first record for each employee ID.
df = df.drop_duplicates(subset=["EmployeeNumber"], keep="first").copy()

# Impute numeric missing values with medians and categorical missing values with modes.
for c in df.columns:
    if df[c].isna().any():
        if pd.api.types.is_numeric_dtype(df[c]):
            df[c] = df[c].fillna(df[c].median())
        else:
            df[c] = df[c].fillna(df[c].mode(dropna=True).iloc[0])

# Restore integer types for numeric columns.
for c in numeric_cols:
    df[c] = df[c].round().astype("int64")

# Add a binary attrition indicator.
df["AttritionFlag"] = df["Attrition"].map({"No": 0, "Yes": 1}).astype("int64")

# Apply logical tenure checks.
for c in ["YearsInCurrentRole","YearsSinceLastPromotion","YearsWithCurrManager"]:
    df[c] = np.minimum(df[c], df["YearsAtCompany"])

# Remove constant/non-informative fields.
df = df.drop(columns=["EmployeeCount","Over18","StandardHours"])

# Export cleaned records.
df.to_csv("week1_hr_cleaned_dataset.csv", index=False)
print("Cleaned shape:", df.shape)
print("Missing cells:", int(df.isna().sum().sum()))
print("Duplicate employee IDs:", int(df["EmployeeNumber"].duplicated().sum()))
