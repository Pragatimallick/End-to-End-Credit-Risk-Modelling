
from pathlib import Path
import joblib
import pandas as pd

# Project directories
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data" / "processed"
MODEL_DIR = BASE_DIR / "models"

# Load the saved Logistic Regression model
model_path = MODEL_DIR / "final_logistic_regression_pd_model.pkl"
model = joblib.load(model_path)

# Load modelling dataset
df = pd.read_csv(DATA_DIR / "pd_modeling_dataset.csv")

# Exclude target and non-predictor columns
features_to_remove = [
    "default_flag",
    "monthly_debt_burden_ratio",
    "loan_to_monthly_income_ratio",
    "loan_status",
    "ead_inr_synthetic",
    "recovery_amount_inr_synthetic",
    "lgd_synthetic",
    "has_prior_delinquency",
    "has_prior_default"
]

X = df.drop(columns=features_to_remove, errors="ignore")

# Select one observation for testing
sample = X.iloc[[0]]

# Generate default probability
probability = model.predict_proba(sample)[:, 1][0]

# Apply the selected classification threshold
threshold = 0.20
prediction = int(probability >= threshold)

print("Saved model loaded successfully!")
print("Predicted Probability of Default:", round(probability, 4))
print("Classification Threshold:", threshold)
print("Predicted Default Class:", prediction)
