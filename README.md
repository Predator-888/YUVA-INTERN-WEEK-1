# HR Data Collection & Preparation – Week 1 Virtual Internship

## Project Overview

This project focuses on the fundamentals of HR data collection, cleaning, preparation, and validation. The objective is to transform raw employee data into a structured and analysis-ready dataset using Python, Excel, and data-cleaning techniques.

A realistic simulated HR employee dataset containing demographic, employment, compensation, performance, satisfaction, and attrition information was used for this project.

## Objectives

- Collect or generate realistic HR-related employee data.
- Understand the structure and characteristics of an HR dataset.
- Identify and handle missing and incorrect values.
- Remove duplicate employee records.
- Standardize categorical values and data formats.
- Convert columns into appropriate data types.
- Validate the cleaned dataset.
- Document the data-cleaning methodology and results.

## Dataset Description

The project uses a simulated HR dataset containing 500 initial employee records.

The dataset includes information such as:

- Employee ID and age
- Department and job role
- Gender and marital status
- Education and education field
- Monthly income and salary information
- Job satisfaction and performance ratings
- Business travel and overtime
- Years of experience and company tenure
- Employee attrition status

**Note:** The dataset is simulated for educational purposes and does not represent actual employee information from any organization.

## Tools & Technologies

- Python
- Pandas
- NumPy
- Microsoft Excel
- CSV

## Data Cleaning Process

The following data preparation steps were performed:

1. **Data Inspection:** Examined dataset dimensions, column names, data types, and initial records.
2. **Whitespace Removal:** Removed unnecessary leading and trailing spaces from column names and categorical values.
3. **Standardization:** Corrected inconsistent category labels and standardized text formatting.
4. **Data Type Correction:** Converted numeric columns into appropriate numeric data types.
5. **Missing Value Treatment:** Handled missing and invalid values using median imputation for numerical columns and mode imputation for categorical columns.
6. **Duplicate Removal:** Identified duplicate employee IDs and retained only the first occurrence.
7. **Data Validation:** Checked employee ID uniqueness, missing values, attrition categories, and tenure consistency.
8. **Feature Creation:** Created an AttritionFlag column, where 0 represents No and 1 represents Yes.
9. **Column Optimization:** Removed constant and non-informative columns.

## Dataset Results

| Description | Result |
|---|---:|
| Initial employee records | 500 |
| Duplicate records removed | 1 |
| Final employee records | 499 |
| Missing values after cleaning | 0 |
| Employees marked as attrited | 70 |
| Attrition rate | 14.03% |
| Average company tenure | 5.70 years |

## Project Deliverables

- `week1_hr_raw_simulated.csv` – Original simulated dataset.
- `week1_hr_cleaned_dataset.csv` – Cleaned and validated dataset.
- `week1_hr_data_preparation.xlsx` – Excel workbook containing cleaned data, cleaning log, data dictionary, validation results, and KPI summary.
- `week1_cleaning_script.py` – Python script documenting the data-cleaning process.
- `week1_hr_methodology_report.docx` – Report explaining the methodology, cleaning procedures, and validation results.

## How to Run the Project

1. Clone or download this repository.
2. Install the required Python libraries:

   ```bash
   pip install pandas numpy
   ```

3. Keep the raw CSV and Python script in the same directory.
4. Run the cleaning script:

   ```bash
   python week1_cleaning_script.py
   ```

5. The cleaned dataset will be exported as `week1_hr_cleaned_dataset.csv`.

## Key Learnings

- Understanding HR employee data and its structure.
- Applying practical data-cleaning techniques.
- Handling missing, incorrect, and duplicate records.
- Standardizing data for consistency.
- Performing data validation and quality checks.
- Preparing structured datasets for further HR analytics.

## Limitations

The dataset is simulated and intended only for educational purposes. Absenteeism could not be calculated because the dataset does not contain employee absence days or hours.

## Conclusion

This project provided practical experience in HR data collection, cleaning, preparation, and validation. The resulting dataset is structured and ready for further HR analytics, visualization, and reporting activities.

---

**Project:** HR Data Collection & Preparation  
**Internship:** Virtual Internship – Week 1  
**Focus Area:** Human Resources Analytics and Data Preparation
