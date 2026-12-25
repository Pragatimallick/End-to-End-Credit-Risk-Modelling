
from pathlib import Path
import sqlite3
import joblib
import pandas as pd
import numpy as np

# --------------------------------------------------
# 1. PROJECT PATHS
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "credit_risk_project.db"
MODEL_PATH = BASE_DIR / "models" / "final_logistic_regression_pd_model.pkl"

# --------------------------------------------------
# 2. LOAD TRAINED MODEL
# --------------------------------------------------

model = joblib.load(MODEL_PATH)

print("Logistic Regression model loaded successfully.")

# --------------------------------------------------
# 3. CONNECT TO SQLITE DATABASE
# --------------------------------------------------

connection = sqlite3.connect(DB_PATH)

# Load database tables
loans = pd.read_sql_query("SELECT * FROM loans", connection)

customers = pd.read_sql_query(
    """
    SELECT
        customer_id,
        age,
        employment_length_years,
        employment_type,
        education,
        home_ownership,
        marital_status
    FROM customers
    """,
    connection
)

macro = pd.read_sql_query(
    "SELECT * FROM macroeconomic",
    connection
)

print("Loans loaded:", len(loans))
print("Customers loaded:", len(customers))
print("Macroeconomic records loaded:", len(macro))

# --------------------------------------------------
# 4. MERGE LOAN AND CUSTOMER DATA
# --------------------------------------------------

data = pd.merge(
    loans,
    customers,
    on="customer_id",
    how="left",
    validate="many_to_one"
)

data["loan_origination_date"] = pd.to_datetime(
    data["loan_origination_date"],
    errors="coerce"
)

macro["month"] = pd.to_datetime(
    macro["month"],
    errors="coerce"
)

data["origination_month"] = (
    data["loan_origination_date"].dt.to_period("M")
)

macro["origination_month"] = macro["month"].dt.to_period("M")

macro_features = [
    "india_gdp_growth_pct_synthetic",
    "india_cpi_inflation_pct_synthetic",
    "unemployment_rate_pct_synthetic",
    "policy_rate_pct_synthetic"
]

macro_monthly = macro[
    ["origination_month"] + macro_features
].drop_duplicates(subset="origination_month")

data = pd.merge(
    data,
    macro_monthly,
    on="origination_month",
    how="left",
    validate="many_to_one"
)

print("Merged dataset:", data.shape)

# --------------------------------------------------
# 5. BORROWER FEATURE ENGINEERING
# --------------------------------------------------

data["age_group"] = pd.cut(
    data["age"],
    bins=[17, 25, 35, 45, 55, 65, 100],
    labels=[
        "18-25",
        "26-35",
        "36-45",
        "46-55",
        "56-65",
        "Above 65"
    ]
)

# Original income quartile boundaries recovered
# from the training dataset.
income_bins = [
    120000,
    446487,
    642856,
    936555.5,
    5000000
]

data["income_group"] = pd.cut(
    data["annual_income_inr"],
    bins=income_bins,
    labels=[
        "Low",
        "Medium-Low",
        "Medium-High",
        "High"
    ],
    include_lowest=True
)

data["employment_experience_ratio"] = (
    data["employment_length_years"]
    / data["age"].replace(0, np.nan)
)

# --------------------------------------------------
# 6. FINANCIAL FEATURE ENGINEERING
# --------------------------------------------------

data["existing_debt_to_annual_income"] = (
    data["existing_debt_inr"]
    / data["annual_income_inr"].replace(0, np.nan)
)

# --------------------------------------------------
# 7. LOAN FEATURE ENGINEERING
# --------------------------------------------------

data["loan_amount_category"] = pd.cut(
    data["loan_amount_inr"],
    bins=[-np.inf, 100000, 500000, 1000000, np.inf],
    labels=[
        "Below 1 lakh",
        "1-5 lakh",
        "5-10 lakh",
        "Above 10 lakh"
    ]
)

data["tenure_category"] = pd.cut(
    data["tenure_months"],
    bins=[0, 12, 36, 60, np.inf],
    labels=[
        "Up to 12 months",
        "13-36 months",
        "37-60 months",
        "Above 60 months"
    ]
)

data["origination_year"] = (
    data["loan_origination_date"].dt.year
)

data["origination_month_number"] = (
    data["loan_origination_date"].dt.month
)

# --------------------------------------------------
# 8. CREDIT HISTORY FEATURE ENGINEERING
# --------------------------------------------------

data["credit_history_category"] = pd.cut(
    data["credit_history_years"],
    bins=[-np.inf, 2, 5, 10, np.inf],
    labels=[
        "Below 2 years",
        "2-5 years",
        "5-10 years",
        "Above 10 years"
    ]
)

# --------------------------------------------------
# 9. SELECT MODEL FEATURES
# --------------------------------------------------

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

X = data[selected_features].copy()

# --------------------------------------------------
# 10. GENERATE PD PREDICTIONS
# --------------------------------------------------

predicted_probabilities = model.predict_proba(X)[:, 1]

threshold = 0.20

data["predicted_pd"] = predicted_probabilities

data["predicted_default_flag"] = (
    data["predicted_pd"] >= threshold
).astype(int)

# --------------------------------------------------
# 11. ASSIGN RISK CATEGORIES
# --------------------------------------------------

data["risk_category"] = pd.cut(
    data["predicted_pd"],
    bins=[-np.inf, 0.10, 0.20, np.inf],
    labels=[
        "Low Risk",
        "Medium Risk",
        "High Risk"
    ],
    right=False
).astype(str)

# --------------------------------------------------
# 12. SAVE PREDICTIONS TO SQLITE
# --------------------------------------------------

prediction_results = data[
    [
        "loan_id",
        "customer_id",
        "predicted_pd",
        "predicted_default_flag",
        "risk_category"
    ]
].copy()

prediction_results["classification_threshold"] = threshold

prediction_results.to_sql(
    "pd_predictions",
    connection,
    if_exists="replace",
    index=False
)

# --------------------------------------------------
# 13. DISPLAY RESULTS
# --------------------------------------------------

print("\nPortfolio PD Prediction Completed")

print("Total loans scored:", len(prediction_results))

print("\nRisk Category Distribution:")
print(
    prediction_results["risk_category"]
    .value_counts()
)

print("\nAverage Predicted PD:")
print(
    round(
        prediction_results["predicted_pd"].mean() * 100,
        2
    ),
    "%"
)

print("\nPredicted Default Classification:")
print(
    prediction_results["predicted_default_flag"]
    .value_counts()
)

print("\nPredictions successfully saved to SQLite.")

connection.close()
