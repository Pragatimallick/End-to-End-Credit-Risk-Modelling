# End-to-End Credit Risk Modelling and Portfolio Monitoring System

## 1. Project Overview

An end-to-end credit risk analytics project developed using Python, Machine Learning, SQLite, SQL, Power BI and Streamlit.

The system analyses customer and loan-level information to predict the Probability of Default (PD), estimate potential credit losses, assess portfolio exposure and monitor changes in borrower risk profiles.

It integrates predictive modelling, portfolio analytics, database management and interactive visualisation into a unified credit risk analytics framework.

**Project Status:** Ongoing Development

---

## 2. Key Features

- **Data Engineering:** Data cleaning, quality assessment, exploratory analysis and feature engineering.
- **Predictive Modelling:** Loan default prediction using Logistic Regression and Random Forest.
- **Portfolio Analytics:** PD scoring, risk segmentation, exposure analysis and illustrative Expected Loss estimation.
- **Database Management:** Structured data storage and portfolio analysis using SQLite and SQL.
- **Risk Monitoring:** Historical portfolio comparisons, PD trends and borrower-level risk migration.
- **Credit Risk Alerts:** Identification of deteriorating borrowers and newly high-risk accounts.
- **Stress Testing:** Analysis of portfolio sensitivity to changing economic conditions.
- **Interactive Assessment:** Individual and bulk loan assessment through Streamlit.
- **Business Intelligence:** Interactive Power BI dashboards for portfolio-level insights.

---

## 3. Technology Stack

| Category | Tools |
|---|---|
| Programming | Python |
| Data Analysis | Pandas, NumPy |
| Machine Learning | Scikit-learn |
| Data Visualisation | Matplotlib, Seaborn |
| Business Intelligence | Power BI |
| Database | SQLite |
| Query Language | SQL |
| Application Development | Streamlit |
| Development Environment | VS Code |
| Version Control | Git, GitHub |

---

## 4. Machine Learning Results

Two classification models were developed to predict loan default probability:

1. Logistic Regression
2. Random Forest

### Model Validation Strategy

A chronological train-validation-test split was used to evaluate model performance across different time periods.

| Dataset | Period | Observations |
|---|---|---:|
| Training | 2021–2022 | 3,209 |
| Validation | 2023 | 1,642 |
| Testing | 2024 | 1,649 |

A classification threshold of **0.20** was selected based on validation F1-score performance.

### Test Performance Comparison

| Metric | Logistic Regression | Random Forest |
|---|---:|---:|
| Accuracy | 80.11% | 72.47% |
| Precision | 46.61% | 35.65% |
| Recall | 51.80% | 60.66% |
| F1-score | 49.07% | 44.90% |
| ROC-AUC | 74.88% | 73.85% |
| Average Precision | 53.17% | 46.53% |
| Brier Score | 0.1260 | 0.1270 |
| Log Loss | 0.4107 | 0.4130 |

**Model Selection:** Logistic Regression was retained as the leading model based on its overall test performance. Random Forest achieved higher recall.

---

## 5. Portfolio Risk Analysis

The trained Logistic Regression model was used to score a portfolio of 6,500 loans.

### Portfolio Summary

| Metric | Result |
|---|---:|
| Total Loans Scored | 6,500 |
| Average Predicted PD | 18.16% |
| High Risk Loans | 1,984 |
| Medium Risk Loans | 2,430 |
| Low Risk Loans | 2,086 |
| Total Portfolio Exposure | ₹1,619.65 Million |
| Illustrative Expected Loss | ₹272.83 Million |

### Risk Classification

| Risk Category | PD Range |
|---|---|
| Low Risk | PD < 10% |
| Medium Risk | 10% ≤ PD < 20% |
| High Risk | PD ≥ 20% |

### Expected Loss Methodology

Expected Loss is estimated using:

**EL = PD × EAD × LGD**

Where:

- **PD:** Probability of Default
- **EAD:** Exposure at Default
- **LGD:** Loss Given Default

A fixed LGD assumption of 70% is used for illustrative portfolio-level estimates. This assumption is based on the observed average LGD of approximately 69.89% among defaulted loans.

The resulting estimate is illustrative and does not represent a separately trained LGD model or a regulatory Expected Credit Loss calculation.

---

## 6. Dashboard & Application

### Power BI Dashboard

The Power BI dashboard contains four analytical sections:

- **Executive Overview:** Portfolio KPIs, loan distribution and exposure.
- **Portfolio Risk Analysis:** Risk segmentation, exposure and borrower characteristics.
- **Credit Risk & Stress Testing:** Credit risk analysis and economic scenario assessment.
- **PD & Portfolio Risk Monitoring:** Predicted PD and portfolio risk indicators.

### Streamlit Application

The application provides three interactive modules:

**Individual Loan Assessment**
- Individual borrower and loan information input.
- Predicted Probability of Default.
- Default classification and risk categorisation.

**Bulk Loan Assessment**
- CSV and Excel file uploads.
- Bulk PD prediction and risk classification.
- Portfolio risk distribution and exposure analysis.
- Illustrative Expected Loss estimation.
- High-risk loan identification.
- Downloadable prediction results.

**Portfolio Monitoring**
- Historical and latest portfolio snapshot comparison.
- Average PD trend monitoring.
- Risk distribution comparison.
- Borrower-level risk migration matrix.
- Identification of deteriorating and newly high-risk borrowers.
- Credit risk alerts with severity classification.
- Downloadable alert reports.

---

## 7. Project Structure

```text
End-to-End-Credit-Risk-Modelling/
│
├── data/
│
├── src/
│   ├── app.py
│   └── predict_credit_risk.py
│
├── models/
│
├── sql/
│
├── powerbi/
│
├── reports/
│
├── README.md
├── requirements.txt
└── .gitignore

## **8. Limitations**

- **Synthetic Dataset:** The project uses synthetic customer, loan, repayment and macroeconomic data. It may not fully represent actual borrower behaviour or real-world lending conditions.
- **Model Generalisation:** Performance on synthetic data does not guarantee predictive accuracy on real-world lending portfolios.
- **Probability Calibration:** Predicted default probabilities require further calibration and validation using representative lending data.
- **LGD Estimation:** Expected Loss calculations use a fixed LGD assumption of 70%, rather than a separately trained and validated LGD model.
- **Economic Stress Testing:** Results depend on the assumptions and hypothetical economic scenarios used and may not capture every source of macroeconomic risk.
- **Model Explainability:** Further analysis using techniques such as SHAP and feature importance is required to improve model interpretability.
- **Data and Model Governance:** Production-level security, access controls, audit trails, fairness monitoring and regulatory validation require further development.
- **Deployment:** The application is an analytical prototype and requires additional testing, monitoring and infrastructure improvements before production deployment.

## **Project Progress**

### **Completed**

- [x] GitHub repository setup and project structure.
- [x] Data cleaning and quality assessment using Python and Pandas.
- [x] Exploratory Data Analysis.
- [x] Feature engineering and modelling dataset preparation.
- [x] Logistic Regression and Random Forest development.
- [x] Model performance evaluation and comparison.
- [x] Chronological training, validation and testing.
- [x] Portfolio-level PD scoring.
- [x] Portfolio exposure and illustrative Expected Loss analysis.
- [x] SQLite database creation and initial data loading.
- [x] SQL-based portfolio analysis and risk queries.
- [x] Power BI executive overview dashboard.
- [x] Power BI portfolio risk analysis.
- [x] Credit risk and economic stress testing dashboard.
- [x] Streamlit individual loan assessment.
- [x] Streamlit bulk loan assessment.
- [x] Historical portfolio monitoring and comparisons.
- [x] Borrower-level risk migration analysis.
- [x] Credit risk alerts and downloadable reports.
- [x] Historical portfolio PD trend visualisation.

### **In Progress**

- [ ] Integration of Streamlit modelling outputs with SQLite.
- [ ] Historical portfolio exposure trend monitoring.
- [ ] Further historical snapshot validation.
- [ ] Model refinement and probability calibration.
- [ ] Advanced portfolio monitoring and risk analytics.
- [ ] End-to-end workflow integration.

### **Upcoming**

- [ ] Economic scenario sensitivity analysis within Streamlit.
- [ ] Advanced PD and Expected Loss scenario analysis.
- [ ] Model interpretation and business recommendations.
- [ ] Improved automated reporting.
- [ ] End-to-end system testing.
- [ ] Final technical documentation.
- [ ] Application deployment and further enhancements.