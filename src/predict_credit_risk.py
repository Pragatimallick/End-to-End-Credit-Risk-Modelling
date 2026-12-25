from pathlib import Path
import joblib
import pandas as pd

# Project directories
BASE_DIR = Path(__file__).resolve().parent.parent
MODEL_DIR = BASE_DIR / "models"

# Load trained Logistic Regression model
MODEL_PATH = MODEL_DIR / "final_logistic_regression_pd_model.pkl"

model = joblib.load(MODEL_PATH)


def predict_credit_risk(input_data):

    # Convert input into DataFrame
    input_df = pd.DataFrame([input_data])

    # Predict Probability of Default
    pd_probability = model.predict_proba(input_df)[0][1]

    # Apply classification threshold
    threshold = 0.20
    default_prediction = int(pd_probability >= threshold)

    # Assign risk category
    if pd_probability < 0.10:
        risk_category = "Low Risk"
    elif pd_probability < 0.20:
        risk_category = "Medium Risk"
    else:
        risk_category = "High Risk"

    return {
        "Probability of Default": round(pd_probability, 4),
        "Default Prediction": default_prediction,
        "Risk Category": risk_category
    }


if __name__ == "__main__":

    # Example borrower and loan information
    sample_input = {
        "age": 30,
        "annual_income_inr": 600000,
        "employment_length_years": 5,
        "employment_experience_ratio": 0.1667,
        "monthly_income_inr": 50000,
        "monthly_debt_obligations_inr": 10000,
        "existing_debt_inr": 100000,
        "loan_amount_inr": 300000,
        "interest_rate_annual_pct": 12,
        "tenure_months": 36,
        "prior_default_flag": 0,
        "prior_delinquency_count": 0,
        "credit_history_years": 5,
        "debt_to_income_ratio": 0.20,
        "loan_to_annual_income_ratio": 0.50,
        "credit_utilization_ratio": 0.30,
        "existing_debt_to_annual_income": 0.1667,
        "origination_year": 2024,
        "origination_month_number": 6,
        "india_gdp_growth_pct_synthetic": 6.5,
        "india_cpi_inflation_pct_synthetic": 5.0,
        "unemployment_rate_pct_synthetic": 7.0,
        "policy_rate_pct_synthetic": 6.5,
        "employment_type": "Salaried",
        "education": "Graduate",
        "home_ownership": "Rented",
        "marital_status": "Single",
        "loan_purpose": "Personal",
        "age_group": "26-35",
        "income_group": "Medium-High",
        "loan_amount_category": "1-5 lakh",
        "tenure_category": "Medium",
        "credit_history_category": "Moderate"
    }

    result = predict_credit_risk(sample_input)

    print("\nCredit Risk Prediction")
    print("----------------------")

    for key, value in result.items():
        print(f"{key}: {value}")
