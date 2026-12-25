import os
import joblib
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.calibration import CalibratedClassifierCV
from sklearn.calibration import calibration_curve
from sklearn.model_selection import TimeSeriesSplit
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    roc_auc_score,
    average_precision_score,
    brier_score_loss,
    log_loss,
    confusion_matrix,
    classification_report,
    brier_score_loss
)

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data" / "processed"
MODEL_DIR = BASE_DIR / "models"
REPORT_DIR = BASE_DIR / "reports"
MODEL_DIR.mkdir(parents=True, exist_ok=True)
REPORT_DIR.mkdir(parents=True, exist_ok=True)
df = pd.read_csv(DATA_DIR / "pd_modeling_dataset.csv")

# Sort records chronologically
df = df.sort_values(
    by=["origination_year", "origination_month_number"]
).reset_index(drop=True)
print("\nAvailable dataset columns:")
print(df.columns.tolist())
print("\nOrigination year distribution:")
print(df["origination_year"].value_counts().sort_index())
print("\nOrigination month distribution:")
print("\nDefault rate by origination year:")
print(
    df.groupby("origination_year")["default_flag"]
    .agg(["count", "sum", "mean"])
)
print(df["origination_month_number"].value_counts().sort_index())
print("=" * 65)
print("=" * 65)
print("\nDataset shape:", df.shape)
target = "default_flag"

#Final feature selection
# Final feature selection
features_to_remove = [
     "monthly_debt_burden_ratio",
    "loan_to_monthly_income_ratio",
    "loan_status",
    "ead_inr_synthetic",
    "recovery_amount_inr_synthetic",
    "lgd_synthetic",
    "has_prior_delinquency",
    "has_prior_default"
]

X = df.drop(columns=[target] + features_to_remove, errors="ignore")
print("\nExcluded columns:", features_to_remove)
print("\nRemaining columns:")
print(X.columns.tolist())
y = df[target]
assert target not in X.columns
print("\nNumber of final predictors:", X.shape[1])
print("Target distribution:")
print(y.value_counts())
print("\nDefault rate:", round(y.mean() * 100, 2), "%")

#Identified numerical and categorical features
numerical_features = X.select_dtypes(include=["int64", "float64"]).columns.tolist()
categorical_features = X.select_dtypes(include=["object", "category", "bool"]).columns.tolist()
print("\nNumerical features:", len(numerical_features))
print("Categorical features:", len(categorical_features))

# Train-validation-test split
# Chronological train-validation-test split

train_mask = df["origination_year"] <= 2022
validation_mask = df["origination_year"] == 2023
test_mask = df["origination_year"] == 2024

# Chronological train-validation-test split

train_mask = df["origination_year"] <= 2022
validation_mask = df["origination_year"] == 2023
test_mask = df["origination_year"] == 2024

X_train = X.loc[train_mask]
y_train = y.loc[train_mask]

X_val = X.loc[validation_mask]
y_val = y.loc[validation_mask]

X_test = X.loc[test_mask]
y_test = y.loc[test_mask]

print("\nChronological Dataset Split:")
print("Training records:", len(X_train))
print("Validation records:", len(X_val))
print("Testing records:", len(X_test))

# Data Preprocessing
numerical_pipeline = Pipeline(steps=[
    ("imputer", SimpleImputer(strategy="median")),
    ("scaler", StandardScaler())
])

categorical_pipeline = Pipeline(steps=[
    ("imputer", SimpleImputer(strategy="most_frequent")),
    ("encoder", OneHotEncoder(handle_unknown="ignore"))
])

preprocessor = ColumnTransformer(transformers=[
    ("numerical", numerical_pipeline, numerical_features),
    ("categorical", categorical_pipeline, categorical_features)
])

print("\nTraining records:", X_train.shape[0])
print("Validation records:", X_val.shape[0])
print("Testing records:", X_test.shape[0])

#Data Preprocessing
numerical_pipeline = Pipeline(steps=[
    ("imputer", SimpleImputer(strategy="median")),
    ("scaler", StandardScaler())
])
categorical_pipeline = Pipeline(steps=[
    ("imputer", SimpleImputer(strategy="most_frequent")),
    ("encoder", OneHotEncoder(handle_unknown="ignore"))
])
preprocessor = ColumnTransformer(transformers=[
    ("numerical", numerical_pipeline, numerical_features),
    ("categorical", categorical_pipeline, categorical_features)
])

#Defined tuned models
logistic_pipeline = Pipeline(steps=[
    ("preprocessor", preprocessor),
    ("model", LogisticRegression(
        C=0.01,
        class_weight=None,
        max_iter=2000,
        random_state=42
    ))])
random_forest_pipeline = Pipeline(steps=[
    ("preprocessor", preprocessor),
    ("model", RandomForestClassifier(
        n_estimators=400,
        max_depth=10,
        min_samples_leaf=5,
        class_weight="balanced",
        random_state=42,
        n_jobs=-1
    ))])

#Probability Calibration
print("\nCalibrating Logistic Regression...")
logistic_model = CalibratedClassifierCV(
    estimator=logistic_pipeline,
    method="sigmoid",
    cv=TimeSeriesSplit(n_splits=5)
)
logistic_model.fit(X_train, y_train)
print("\nCalibrating Random Forest...")
random_forest_model = CalibratedClassifierCV(
    estimator=random_forest_pipeline,
    method="sigmoid",
    cv=5
)
random_forest_model.fit(X_train, y_train)

# Threshold Optimisation
models = {
    "Logistic Regression": logistic_model,
    "Random Forest": random_forest_model
}

thresholds = np.arange(0.10, 0.91, 0.05)

for model_name, model in models.items():

    print("\n" + "=" * 65)
    print(f"THRESHOLD ANALYSIS: {model_name.upper()}")
    print("=" * 65)

    predicted_probabilities = model.predict_proba(X_val)[:, 1]

    threshold_results = []

    for threshold in thresholds:

        predicted_classes = (
            predicted_probabilities >= threshold
        ).astype(int)

        precision = precision_score(
            y_val, predicted_classes, zero_division=0
        )

        recall = recall_score(
            y_val, predicted_classes, zero_division=0
        )

        f1 = f1_score(
            y_val, predicted_classes, zero_division=0
        )

        tn, fp, fn, tp = confusion_matrix(
            y_val, predicted_classes
        ).ravel()

        threshold_results.append({
            "Threshold": round(threshold, 2),
            "Precision": precision,
            "Recall": recall,
            "F1_Score": f1,
            "False_Positives": fp,
            "False_Negatives": fn
        })

    threshold_df = pd.DataFrame(threshold_results)

    print(threshold_df.round(4).to_string(index=False))

    threshold_df.to_csv(
        REPORT_DIR / f"{model_name.lower().replace(' ', '_')}_threshold_analysis.csv",
        index=False
    )

#Evaluate both models
models = {
    "Logistic Regression": logistic_model,
    "Random Forest": random_forest_model
}
results = []
prediction_outputs = []
# Final Test Evaluation Using Selected Thresholds

thresholds_by_model = {
    "Logistic Regression": 0.20,
    "Random Forest": 0.20
}

results = []
prediction_outputs = []

for model_name, model in models.items():

    print("\n" + "=" * 65)
    print(model_name.upper())
    print("=" * 65)

    predicted_probabilities = model.predict_proba(X_test)[:, 1]

    threshold = thresholds_by_model[model_name]

    predicted_classes = (
        predicted_probabilities >= threshold
    ).astype(int)

    accuracy = accuracy_score(y_test, predicted_classes)

    precision = precision_score(
        y_test, predicted_classes, zero_division=0
    )

    recall = recall_score(
        y_test, predicted_classes, zero_division=0
    )

    f1 = f1_score(
        y_test, predicted_classes, zero_division=0
    )

    roc_auc = roc_auc_score(y_test, predicted_probabilities)

    avg_precision = average_precision_score(
        y_test, predicted_probabilities
    )

    brier = brier_score_loss(
        y_test, predicted_probabilities
    )

    loss = log_loss(y_test, predicted_probabilities)

    # Calibration / Reliability Analysis
    fraction_of_positives, mean_predicted_value = calibration_curve(
        y_test,
        predicted_probabilities,
        n_bins=10,
        strategy="uniform"
    )

    calibration_results = pd.DataFrame({
        "Mean_Predicted_PD": mean_predicted_value,
        "Actual_Default_Rate": fraction_of_positives
    })

    calibration_results.to_csv(
        REPORT_DIR / f"{model_name.lower().replace(' ', '_')}_calibration.csv",
        index=False
    )

    cm = confusion_matrix(y_test, predicted_classes)

    print("\nSelected Threshold:", threshold)
    print("Accuracy:", round(accuracy, 4))
    print("Precision:", round(precision, 4))
    print("Recall:", round(recall, 4))
    print("F1 Score:", round(f1, 4))
    print("ROC-AUC:", round(roc_auc, 4))
    print("Average Precision:", round(avg_precision, 4))
    print("Brier Score:", round(brier, 4))
    print("Log Loss:", round(loss, 4))

    print("\nConfusion Matrix:")
    print(cm)

    print("\nClassification Report:")
    print(classification_report(
        y_test,
        predicted_classes,
        zero_division=0
    ))

    results.append({
        "Model": model_name,
        "Threshold": threshold,
        "Accuracy": accuracy,
        "Precision": precision,
        "Recall": recall,
        "F1_Score": f1,
        "ROC_AUC": roc_auc,
        "Average_Precision": avg_precision,
        "Brier_Score": brier,
        "Log_Loss": loss
    })

    prediction_outputs.append(pd.DataFrame({
        "actual_default_flag": y_test.to_numpy(),
        "predicted_default_probability": predicted_probabilities,
        "predicted_default_class": predicted_classes,
        "model": model_name
    }, index=y_test.index))

# Model Comparison
results_df = pd.DataFrame(results)

print("\n" + "=" * 65)
print("Final Model Comparison")
print("=" * 65)
print(results_df.round(4).to_string(index=False))

# Save model comparison
results_df.to_csv(
    REPORT_DIR / "final_pd_model_comparison.csv",
    index=False
)

# Save test predictions
predictions_df = pd.concat(prediction_outputs)
predictions_df.index.name = "original_row_index"

predictions_df.to_csv(
    REPORT_DIR / "final_pd_test_predictions.csv"
)

# Save trained models
joblib.dump(
    logistic_model,
    MODEL_DIR / "final_logistic_regression_pd_model.pkl"
)

joblib.dump(
    random_forest_model,
    MODEL_DIR / "final_random_forest_pd_model.pkl"
)

print("\nAll model outputs saved successfully.")