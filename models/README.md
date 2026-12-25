# Trained Machine Learning Models

This folder contains trained machine learning models and related artefacts generated during the credit risk modelling project.

## Available Models

### 1. Logistic Regression
- File: `final_logistic_regression_pd_model.pkl`
- Purpose: Predicts the Probability of Default (PD) for loan observations.
- Status: Selected as the leading candidate model.

### 2. Random Forest
- File: `final_random_forest_pd_model.pkl`
- Purpose: Predicts the Probability of Default (PD) using an ensemble-based classification approach.
- Status: Retained as a comparison model.

## Model Selection

Logistic Regression was selected as the leading candidate based on its stronger overall performance on the chronological test dataset.

The classification threshold selected using validation data was 0.20.

## Important Performance Metrics

| Metric | Logistic Regression |
|---|---:|
| Accuracy | 80.11% |
| Precision | 46.61% |
| Recall | 51.80% |
| F1-score | 49.07% |
| ROC-AUC | 0.7488 |
| Brier Score | 0.1260 |

## Model Usage

The saved `.pkl` files contain the trained preprocessing and classification pipelines.

They can be loaded using Python's `joblib` library.

## Reproducibility

The model development and evaluation process is implemented in:

`src/PD_Final_Model.py`

## Important Note

The project uses synthetic credit risk data. These models are developed for educational and portfolio demonstration purposes and are not approved for real-world lending decisions.

Trained model files are excluded from Git tracking through `.gitignore`.