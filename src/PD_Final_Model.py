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
    classification_report
)

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data" / "processed"
df = pd.read_csv(DATA_DIR / "pd_modeling_dataset.csv")
print("=" * 65)
print("=" * 65)
print("\nDataset shape:", df.shape)
target = "default_flag"

#Final feature selection
features_to_remove = [
    "monthly_debt_burden_ratio",
    "loan_to_monthly_income_ratio"
]
X = df.drop(columns=[target] + features_to_remove, errors="ignore")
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

#Train-test split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.20, random_state=42, stratify=y)
print("\nTraining records:", X_train.shape[0])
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
    cv=5
)
logistic_model.fit(X_train, y_train)
print("\nCalibrating Random Forest...")
random_forest_model = CalibratedClassifierCV(
    estimator=random_forest_pipeline,
    method="sigmoid",
    cv=5
)
random_forest_model.fit(X_train, y_train)

#Evaluate both models
models = {
    "Logistic Regression": logistic_model,
    "Random Forest": random_forest_model
}
results = []
prediction_outputs = []
threshold = 0.50
for model_name, model in models.items():
    print("\n" + "=" * 65)
    print(model_name.upper())
    print("=" * 65)
    predicted_probabilities = model.predict_proba(X_test)[:, 1]
    predicted_classes = (
        predicted_probabilities >= threshold).astype(int)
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

    cm = confusion_matrix(y_test, predicted_classes)
    print("\nAccuracy:", round(accuracy, 4))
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

#Model Comparision
results_df = pd.DataFrame(results)
print("\n" + "=" * 65)
print("Final model comparision")
print("=" * 65)
print(results_df.round(4).to_string(index=False))
results_df.to_csv(base_path + "final_pd_model_comparison.csv", index=False)

#Save
predictions_df = pd.concat(prediction_outputs)
predictions_df.index.name = "original_row_index"
predictions_df.to_csv(base_path + "final_pd_test_predictions.csv")

joblib.dump(logistic_model, base_path + "final_logistic_regression_pd_model.pkl")
joblib.dump(random_forest_model, base_path + "final_random_forest_pd_model.pkl")

print("\n" + "=" * 65)
print("=" * 65)
print("\nSaved files:")
print("1. final_pd_model_comparison.csv")
print("2. final_pd_test_predictions.csv")
print("3. final_logistic_regression_pd_model.pkl")
print("4. final_random_forest_pd_model.pkl")