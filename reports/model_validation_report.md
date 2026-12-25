# Credit Risk Model Validation Report

## 1. Executive Summary

This report evaluates two Probability of Default (PD) classification models developed as part of the End-to-End Credit Risk Modelling and Portfolio Monitoring System.

The models evaluated are:
- Logistic Regression
- Random Forest

The objective is to predict the likelihood of loan default using borrower characteristics, loan information, credit history and macroeconomic variables.

Logistic Regression achieved the stronger overall classification and discrimination performance on the test dataset. Random Forest achieved higher default recall, identifying a larger proportion of actual defaults.

Based on the combined evaluation, Logistic Regression is retained as the leading candidate model.

## 2. Dataset and Validation Design

The modelling dataset contains 6,500 loan observations.

| Dataset characteristic | Value |
|---|---:|
| Total observations | 6,500 |
| Non-default observations | 5,292 |
| Default observations | 1,208 |
| Overall default rate | 18.58% |

### Chronological Data Split

To preserve the temporal ordering of loan observations, the dataset was divided chronologically.

| Dataset | Origination period | Observations |
|---|---|---:|
| Training | 2021–2022 | 3,209 |
| Validation | 2023 | 1,642 |
| Testing | 2024 | 1,649 |
| **Total** | **2021–2024** | **6,500** |

The validation dataset was used for threshold analysis. The test dataset was reserved for final model evaluation.

## 3. Model Development

### 3.1 Logistic Regression

Logistic Regression was implemented as the baseline classification model.

Key configurations:
- Regularisation parameter (C): 0.01
- Maximum iterations: 2,000
- Random state: 42
- Class weighting: None
- Probability calibration: Sigmoid

### 3.2 Random Forest

Random Forest was implemented to capture potentially nonlinear relationships and interactions between predictors.

Key configurations:
- Number of estimators: 400
- Maximum depth: 10
- Minimum samples per leaf: 5
- Class weighting: Balanced
- Random state: 42
- Probability calibration: Sigmoid

### 3.3 Preprocessing

The modelling pipeline included:

- Median imputation for numerical variables.
- Standard scaling for numerical variables.
- Most-frequent imputation for categorical variables.
- One-hot encoding for categorical variables.
- Probability calibration using TimeSeriesSplit.

## 4. Threshold Selection

The classification threshold was evaluated using the 2023 validation dataset.

A threshold of 0.20 was selected for both models based on their validation F1-score performance.

This threshold prioritises a balance between precision and recall rather than relying on the conventional 0.50 threshold.

The threshold was fixed before final evaluation on the 2024 test dataset.

## 5. Test Performance Evaluation

The final models were evaluated on 1,649 observations from 2024.

| Metric | Logistic Regression | Random Forest |
|---|---:|---:|
| Accuracy | 80.11% | 72.47% |
| Precision | 46.61% | 35.65% |
| Recall | 51.80% | 60.66% |
| F1-score | 49.07% | 44.90% |
| ROC-AUC | 0.7488 | 0.7385 |
| Average Precision | 0.5317 | 0.4653 |
| Brier Score | 0.1260 | 0.1270 |
| Log Loss | 0.4107 | 0.4130 |

### 5.1 Interpretation

Logistic Regression achieved stronger overall performance in terms of accuracy, precision, F1-score, ROC-AUC, Average Precision, Brier Score and Log Loss.

Random Forest achieved higher recall, indicating that it identified a greater proportion of actual defaults.

Logistic Regression therefore offers the stronger overall balance, while Random Forest may be relevant in applications where identifying more potential defaults is a higher priority.

## 6. Confusion Matrix Analysis

### Logistic Regression

| | Predicted Non-default | Predicted Default |
|---|---:|---:|
| Actual Non-default | 1,163 | 181 |
| Actual Default | 147 | 158 |

### Random Forest

| | Predicted Non-default | Predicted Default |
|---|---:|---:|
| Actual Non-default | 1,010 | 334 |
| Actual Default | 120 | 185 |

Logistic Regression produced fewer false positives, while Random Forest identified more actual defaults.

This highlights the trade-off between incorrectly flagging non-default loans and missing actual defaults.

## 7. Probability Calibration Assessment

Calibration was assessed by grouping predicted default probabilities into probability bins and comparing the average predicted PD with the observed default rate.

### Logistic Regression

The model showed underestimation of default rates in several probability groups, particularly at higher predicted probabilities.

For example, one probability group had an average predicted PD of approximately 34.47%, compared with an observed default rate of 55.56%.

### Random Forest

Random Forest showed closer alignment in some lower and middle probability groups, but calibration differences remained at higher probability levels.

For example, a group with an average predicted PD of approximately 54.26% had an observed default rate of 71.43%.

### Calibration Conclusion

Neither model demonstrated consistently strong calibration across all probability groups.

The results suggest that further calibration assessment is necessary before the PD estimates can be used for real-world credit decisions.

## 8. Model Selection

Logistic Regression is retained as the leading candidate based on its stronger overall test performance.

The selection considers:
- Higher F1-score.
- Higher precision.
- Higher ROC-AUC.
- Higher Average Precision.
- Slightly better Brier Score and Log Loss.

Random Forest remains a useful comparison model because of its higher recall.

The final model choice should also consider the relative costs of false positives and false negatives in the intended lending environment.

## 9. Limitations

1. The project uses synthetic credit risk data rather than actual institutional loan records.
2. The model's performance cannot be assumed to represent real-world lending performance.
3. Calibration is not consistently strong across probability groups.
4. The selected classification threshold is an experimental threshold, not a business-approved lending policy.
5. Economic variables and portfolio characteristics may behave differently in real lending environments.
6. Further testing on independent, representative datasets is necessary before deployment.

## 10. Conclusion

The project demonstrates an end-to-end approach to Probability of Default modelling using Logistic Regression and Random Forest.

Chronological validation was implemented to preserve temporal ordering and reduce reliance on random data splitting.

Logistic Regression emerged as the leading candidate based on overall classification and discrimination metrics, while Random Forest achieved higher recall.

The calibration assessment highlighted areas requiring further improvement.

Overall, the modelling exercise provides a foundation for credit risk assessment, portfolio monitoring and future model development.