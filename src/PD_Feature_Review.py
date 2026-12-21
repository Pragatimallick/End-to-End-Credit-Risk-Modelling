import pandas as pd
import numpy as np
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data" / "processed"
data = pd.read_csv(DATA_DIR / "pd_modeling_dataset.csv")
print("=" * 60)
print("FEATURE VALIDATION REPORT")
print("=" * 60)

def validate_ratio(name, existing, expected):
    difference = (existing - expected).abs()
    mismatch_count = difference.gt(0.001).sum()
    print(f"\n{name}")
    print("Mismatches:", mismatch_count)
    print("Maximum absolute difference:", difference.max())

#Employment experience ratio
expected_experience = (
    data["employment_length_years"] /
    data["age"].replace(0, np.nan)
)
validate_ratio(
    "Employment Experience Ratio",
    data["employment_experience_ratio"],
    expected_experience
)

#Debt-to-income ratio
expected_dti = (
    data["monthly_debt_obligations_inr"] /
    data["monthly_income_inr"].replace(0, np.nan)
)
validate_ratio(
    "Debt-to-Income Ratio",
    data["debt_to_income_ratio"],
    expected_dti
)

#Loan-to-annual-income ratio
expected_lti = (
    data["loan_amount_inr"] /
    data["annual_income_inr"].replace(0, np.nan)
)
validate_ratio(
    "Loan-to-Annual-Income Ratio",
    data["loan_to_annual_income_ratio"],
    expected_lti
)

#Monthly debt burden ratio
expected_monthly_burden = expected_dti
validate_ratio(
    "Monthly Debt Burden Ratio",
    data["monthly_debt_burden_ratio"],
    expected_monthly_burden
)

#Existing debt to annual income
expected_existing_debt = (
    data["existing_debt_inr"] /
    data["annual_income_inr"].replace(0, np.nan)
)
validate_ratio(
    "Existing Debt to Annual Income",
    data["existing_debt_to_annual_income"],
    expected_existing_debt
)

#Loan to monthly income
expected_loan_monthly = (
    data["loan_amount_inr"] /
    data["monthly_income_inr"].replace(0, np.nan)
)
validate_ratio(
    "Loan to Monthly Income Ratio",
    data["loan_to_monthly_income_ratio"],
    expected_loan_monthly
)


# Identify DTI exceptions
data["expected_dti"] = (
    data["monthly_debt_obligations_inr"] /
    data["monthly_income_inr"].replace(0, np.nan)
)


# Identify DTI exceptions
data["expected_dti"] = (
    data["monthly_debt_obligations_inr"] /
    data["monthly_income_inr"].replace(0, np.nan)
)

data["dti_difference"] = (
    data["debt_to_income_ratio"] - data["expected_dti"]
).abs()

exceptions = data[data["dti_difference"] > 0.001]
print(
    exceptions[[
        "monthly_debt_obligations_inr",
        "monthly_income_inr",
        "debt_to_income_ratio",
        "expected_dti",
        "dti_difference"
    ]].to_string()
)

print("\nNumber of exceptions:", len(exceptions))
