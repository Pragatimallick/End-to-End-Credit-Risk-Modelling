# End-to-End Credit Risk Modelling and Portfolio Monitoring System

## Project Overview

This project focuses on developing an end-to-end Credit Risk Modelling and Portfolio Monitoring System using Python, Machine Learning, SQLite, SQL and Power BI.

The objective is to analyse customer and loan-level data, predict the Probability of Default (PD), estimate potential credit losses, assess portfolio risk and monitor changes in borrower risk profiles over time.

The project follows a practical credit risk analytics workflow, integrating data preparation, exploratory analysis, predictive modelling, database management, portfolio analytics and interactive dashboards.

It also includes a Streamlit application that allows users to assess individual loans, perform bulk loan assessments and monitor portfolio-level credit risk.

**Project Status:** Ongoing Development

---

## Business Objectives

- Analyse customer and loan-level credit risk characteristics.
- Develop machine learning models to predict loan defaults.
- Estimate Probability of Default (PD) and illustrative Expected Loss (EL).
- Assess portfolio exposure and risk concentration.
- Compare portfolio risk across different borrower and loan segments.
- Monitor changes in borrower risk profiles over time.
- Identify deteriorating credit risk and generate portfolio alerts.
- Evaluate potential changes in credit risk under different economic conditions.
- Build interactive dashboards and analytical tools to support credit risk assessment.

---

## Project Workflow

1. **Data Cleaning and Preparation:** Handle missing values, duplicates, inconsistent records and data quality issues.
2. **Exploratory Data Analysis:** Examine customer characteristics, loan distributions and default patterns.
3. **Feature Engineering:** Develop relevant financial, borrower-level and macroeconomic predictors.
4. **Probability of Default Modelling:** Develop and evaluate Logistic Regression and Random Forest models.
5. **Model Evaluation:** Compare model performance using classification and probability-based evaluation metrics.
6. **Database Management:** Store structured data using SQLite and perform SQL-based portfolio analysis.
7. **Portfolio Risk Analysis:** Analyse default rates, exposure, predicted PD and illustrative expected losses.
8. **Portfolio Monitoring:** Track changes in risk categories, borrower-level risk migration and portfolio trends.
9. **Credit Risk Alerts:** Identify deteriorating borrowers and newly high-risk accounts.
10. **Stress Testing:** Evaluate portfolio performance under different economic scenarios.
11. **Dashboard Development:** Present portfolio insights through Power BI and Streamlit.

---

## Technology Stack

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

## Repository Structure

```text
End-to-End-Credit-Risk-Modelling/
│
├── data/
│   └── Dataset documentation and data files
│
├── src/
│   ├── app.py
│   ├── predict_credit_risk.py
│   └── Other Python source files
│
├── models/
│   └── Trained machine learning models
│
├── sql/
│   └── SQL scripts and queries
│
├── powerbi/
│   └── Power BI dashboard files
│
├── reports/
│   └── Analysis and model evaluation reports
│
├── README.md
├── requirements.txt
└── .gitignore