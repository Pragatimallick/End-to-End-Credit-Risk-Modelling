# End-to-End Credit Risk Modelling and Portfolio Monitoring System 

## Project Overview :-
This project focuses on developing an end-to-end Credit Risk Modelling and Portfolio Monitoring system using Python, Machine Learning (ML), SQLite and Power BI. The objective is to analyse customer and loan-level data, predict the probability of loan default, estimate potential credit losses and monitor portfolio risk under different economic conditions. This project follows a practical credit risk analytics workflow, integrating data preparation, predictive modelling, database management and business intelligence to support data-driven credit risk assessment. 

## Business Objectives :-
* Analyse customer and loan-level credit risk characteristics.
* Develop ML models to predict loan defaults.
* Estimate Probability of Default (PD), Loss Given Default (LGD) and Expected Loss (EL).
* Assess portfolio exposure and risk concentration.
* Perform economic stress testing to evaluate potential changes in credit losses.
* Build interactive dashboards for credit portfolio monitoring.

## Project workflow :-
1. **Data cleaning and preparation:** Handle missing values, duplicates, inconsistent records and data quality issues. 
2. **Exploratory Data Analysis:** Examine customer characteristics, loan distributions and default patterns
3. **Feature engineering:** Develop relevant financial and borrower level predictors. 
4. **PD Modelling:** Build and evaluate logistic regression and random forest models. 
5. **Database Management:** Use SQLite for structured data storage and SQL based portfolio analysis.
6. **Porfolio Risk Analysis:** Analyse default rates, exposure and expected credit losses. 
7. **Stress testing:** Evaluate portfolio performance under different economic scenarios. 
8. **Power BI Dashboard:** Present portfolio insights through interactive visualisations. 

## Technology Stack
| Category | Tools |
|---|---|            
| Programming | Python |
| Data Analysis | Pandas, NumPy |
| ML | Scikit-learn |
| Visualisation | Matplotlib, Seaborn, Power BI |
| Database | SQLite |
| Query Language | SQL |
| Version Control | Git, GitHub |

## Repository Structure
```text
End-to-End-Credit-Risk-Modelling/
│
├ data/                 # Dataset documentation
├ src/                  # Python source code
├ sql/                  # SQL scripts and database queries
├ powerbi/              # Power BI dashboard and screenshots
├ models/               # Trained ML models
├ reports/              # Analysis and model evaluation reports 
│
├ README.md
├ requirements.txt
└.gitignore
```
## Current Progress 
### Completed 
- [x] GitHub repository setup and project structure.
- [x] Data cleaning and quality assessment using python and pandas.
- [x] Feature engineering and preparation of the modelling datasets.
- [x] PD modelling using logistic regression and random forest.
- [x] Model performance evaluation and comparison.
- [x] Power BI executive overview dashboard.
- [x] Portfolio risk analysis.
- [x] Credit risk and economic stress testing dashboard.

### In progress
- [ ] SQLite database creation and integration.
- [ ] SQL based portfolio analysis and risk queries.
- [ ] Final model refinement and validation.
- [ ] Integration of modelling outputs with the database.

### Upcoming 
- [ ] Final project documentation.
- [ ] Model interpretation and business recommendations.
- [ ] End-to-End workflow integration.

## Dataset 
The project uses synthetic credit dataset containing customer, loan, repayment and macroeconomic information. The target variable is default_flag, which indicates whether a loan has defaulted. 

## Project Goal
To build a practical credit risk analytics framework that combines statistical analysis, ML, database querying and interactive visualisation to support better credit risk assessment and portfolio monitoring 

**Project status:** Ongoing development

---

## Technology Stack

- **Programming:** Python
- **Machine Learning:** Scikit-learn
- **Data Analysis:** Pandas, NumPy
- **Database:** SQLite, SQL
- **Visualisation:** Power BI
- **Development Environment:** VS Code
- **Version Control:** Git and GitHub

## Machine Learning Models

Two classification models were developed to predict loan default probability:

1. Logistic Regression
2. Random Forest

Logistic Regression was selected as the leading model based on its test performance.

| Metric | Logistic Regression |
|---|---:|
| Accuracy | 80.11% |
| Precision | 46.61% |
| Recall | 51.80% |
| F1-score | 49.07% |
| ROC-AUC | 74.88% |
| Brier Score | 0.1260 |

The model uses a classification threshold of 0.20.

## Portfolio Risk Analysis

The trained model was integrated with SQLite to generate predicted default probabilities for 6,500 loans.

- Total loans scored: 6,500
- Average predicted PD: 18.16%
- High Risk loans: 1,984
- Medium Risk loans: 2,430
- Low Risk loans: 2,086
- Total portfolio exposure: ₹1,619.65 million
- Illustrative expected loss: ₹272.83 million

## Expected Loss Methodology

Illustrative expected loss is calculated using:

Expected Loss = PD × EAD × LGD

A fixed LGD assumption of 70% is used for portfolio-level illustrative estimates. This assumption is based on the observed average LGD of 69.89% among defaulted loans.

This is an illustrative approach and not a separately trained LGD model or regulatory Expected Credit Loss calculation.

## Power BI Dashboard

The Power BI dashboard includes:

- Executive portfolio overview
- Portfolio risk analysis
- Credit risk and stress testing
- Predicted PD and portfolio risk monitoring

The final dashboard monitors loan distribution, predicted default probability, expected losses, loan grades and portfolio exposure across risk categories.

## Project Limitations

- The project uses a synthetic credit risk dataset.
- Model performance on synthetic data does not establish real-world predictive performance.
- Predicted probabilities and risk categories require validation using real-world lending data before operational deployment.
- The fixed LGD assumption is illustrative.
- The model is a prototype for credit risk analytics and portfolio monitoring.

















