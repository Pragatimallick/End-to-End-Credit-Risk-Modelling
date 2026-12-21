import pandas as pd
import numpy as np
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
file_path = BASE_DIR / "data" / "raw" / "synthetic_credit_risk_project_dataset.xlsx"
loans = pd.read_excel(file_path, sheet_name = "Loans")
loans_clean = loans.copy()
loans_clean = loans_clean.drop_duplicates()

categorical_columns = ["loan_purpose", "loan_grade", "loan_status"]
for column in categorical_columns:
    loans_clean[column] = (loans_clean[column].apply(lambda x: x.strip().title()
                                                     if isinstance(x, str) else x))

loans_clean["loan_origination_date"] = pd.to_datetime(loans_clean["loan_origination_date"], errors="coerce")
loans_clean["prior_default_flag"] = (pd.to_numeric(loans_clean["prior_default_flag"], errors="coerce"))
loans_clean["default_flag"] = (pd.to_numeric(loans_clean["default_flag"], errors="coerce"))

#Saved cleaned data
loans_clean.to_csv("loans_clean.csv", index=False)

print("Loans data cleaning completed")

print("\nOriginal dataset shape:", loans.shape)
print("Cleaned dataset shape:", loans_clean.shape)

print("\nCleaned dataset saved as loans_clean.csv")