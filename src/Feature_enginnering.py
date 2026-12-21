import pandas as pd
import numpy as np
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data" / "processed"
customers = pd.read_csv(DATA_DIR / "customers_clean.csv")
loans = pd.read_csv(DATA_DIR / "loans_clean_corrected.csv")
macro = pd.read_csv(DATA_DIR / "macroeconomic_clean.csv")
loans["loan_origination_date"] = pd.to_datetime(loans["loan_origination_date"], errors="coerce")
macro["month"] = pd.to_datetime(macro["month"], errors="coerce")
print("Customers:", customers.shape)
print("Loans:", loans.shape)
print("Macroeconomic:", macro.shape)

# Avoid duplicate annual income column
if "annual_income_inr" in loans.columns:
    customers = customers.drop(
        columns=["annual_income_inr"],
        errors="ignore"
    )

#Merged customer and loan data
data = pd.merge(loans, customers, on="customer_id", how="left", validate="many_to_one")
print("Merged dataset shape:", data.shape)

#Created feature enginnering
data["age_group"] = pd.cut(data["age"], bins=[17, 25, 35, 45, 55, 65, 100],
    labels=[
        "18-25",
        "26-35",
        "36-45",
        "46-55",
        "56-65",
        "Above 65"
    ])
data["income_group"] = pd.qcut(data["annual_income_inr"], q=4, labels=["Low", "Medium-Low", "Medium-High", "High"], duplicates="drop")
data["employment_experience_ratio"] = (data["employment_length_years"] / data["age"].replace(0, np.nan))
print("Borrower features created.")

#Created financial feature engineering
data["monthly_debt_burden_ratio"] = (data["monthly_debt_obligations_inr"] / data["monthly_income_inr"].replace(0, np.nan))
data["existing_debt_to_annual_income"] = (data["existing_debt_inr"] / data["annual_income_inr"].replace(0, np.nan))
data["loan_to_monthly_income_ratio"] = (data["loan_amount_inr"] / data["monthly_income_inr"].replace(0, np.nan))
print("Financial capacity features created.")

#Loan feature engineering
data["loan_amount_category"] = pd.cut(data["loan_amount_inr"], bins=[-np.inf, 100000, 500000, 1000000, np.inf],
    labels=[
        "Below 1 lakh",
        "1-5 lakh",
        "5-10 lakh",
        "Above 10 lakh"
    ])
data["tenure_category"] = pd.cut(data["tenure_months"], bins=[0, 12, 36, 60, np.inf],
    labels=[
        "Up to 12 months",
        "13-36 months",
        "37-60 months",
        "Above 60 months"
    ])
data["origination_year"] = (
    data["loan_origination_date"].dt.year
)
data["origination_month_number"] = (data["loan_origination_date"].dt.month)
print("Loan features created.")

#Created credit history feature engineering
data["credit_history_category"] = pd.cut(data["credit_history_years"], bins=[-np.inf, 2, 5, 10, np.inf],
    labels=[
        "Below 2 years",
        "2-5 years",
        "5-10 years",
        "Above 10 years"
    ])
print("Credit history features created.")

#Added macroeconomic feature
data["origination_month"] = (data["loan_origination_date"].dt.to_period("M"))
macro["origination_month"] = (macro["month"].dt.to_period("M"))
macro_features = [
    "india_gdp_growth_pct_synthetic",
    "india_cpi_inflation_pct_synthetic",
    "unemployment_rate_pct_synthetic",
    "policy_rate_pct_synthetic"
]
macro_monthly = macro[["origination_month"] + macro_features].drop_duplicates(subset="origination_month")
data = pd.merge(data, macro_monthly, on="origination_month", how="left", validate="many_to_one")
print("Loans without matched macroeconomic information:", data["india_gdp_growth_pct_synthetic"].isna().sum())

#Defined target value
target = "default_flag"
print("Target variable:", target)
print("\nTarget distribution:")
print(data[target].value_counts())
print("\nDefault rate:", round(data[target].mean() * 100, 2), "%")

#Selected model features
numerical_features = [
    "age",
    "annual_income_inr",
    "employment_length_years",
    "employment_experience_ratio",
    "monthly_income_inr",
    "monthly_debt_obligations_inr",
    "existing_debt_inr",
    "loan_amount_inr",
    "interest_rate_annual_pct",
    "tenure_months",
    "prior_default_flag",
    "prior_delinquency_count",
    "credit_history_years",
    "debt_to_income_ratio",
    "loan_to_annual_income_ratio",
    "credit_utilization_ratio",
    "existing_debt_to_annual_income",
    "loan_to_monthly_income_ratio",
    "origination_year",
    "origination_month_number"
] + macro_features
categorical_features = [
    "employment_type",
    "education",
    "home_ownership",
    "marital_status",
    "loan_purpose",
    "age_group",
    "income_group",
    "loan_amount_category",
    "tenure_category",
    "credit_history_category"
]
selected_features = numerical_features + categorical_features
selected_features = [
    col for col in selected_features
    if col in data.columns
]
model_data = data[selected_features + [target]].copy()
print("\nSelected numerical features:", len(numerical_features))
print("Selected categorical features:", len(categorical_features))
print("Total available selected features:", len(selected_features))

#Checked missing value
missing_values = (model_data.isnull().sum().to_frame(name="missing_count"))
missing_values["missing_percentage"] = (missing_values["missing_count"] / len(model_data) * 100)
print(missing_values[missing_values["missing_count"] > 0].sort_values("missing_percentage", ascending=False))
print("\nTotal missing values:",model_data.isnull().sum().sum())

#Checked duplicates
print("Duplicate modelling rows:", model_data.duplicated().sum())
print("Missing target values:", model_data[target].isna().sum())

#Checked target class distribution
class_distribution = (model_data[target].value_counts().to_frame(name="loan_count"))
class_distribution["percentage"] = (class_distribution["loan_count"] / len(model_data) * 100)
print(class_distribution.round(2))

#Save
data.to_csv(base_path + "feature_engineered_full_dataset.csv", index=False)
model_data.to_csv(base_path + "pd_modeling_dataset.csv", index=False)
print("Saved: feature_engineered_full_dataset.csv")
print("Saved: pd_modeling_dataset.csv")

print("Total loans:", len(model_data))
print("Total predictors:", len(selected_features))
print("Target variable:", target)
print("Defaulted loans:",(model_data[target] == 1).sum())
print("Non-defaulted loans:",(model_data[target] == 0).sum())