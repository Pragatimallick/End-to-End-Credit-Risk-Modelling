CREATE TABLE IF NOT EXISTS customers (
    customer_id TEXT PRIMARY KEY,
    age INTEGER,
    annual_income_inr REAL,
    employment_length_years REAL,
    employment_type TEXT,
    education TEXT,
    home_ownership TEXT,
    marital_status TEXT,
    employment_length_anomaly INTEGER
);

CREATE TABLE IF NOT EXISTS loans (
    loan_id TEXT PRIMARY KEY,
    customer_id TEXT NOT NULL,
    loan_origination_date TEXT,
    loan_purpose TEXT,
    loan_amount_inr REAL,
    interest_rate_annual_pct REAL,
    tenure_months INTEGER,
    loan_grade TEXT,
    prior_default_flag INTEGER,
    prior_delinquency_count INTEGER,
    credit_history_years REAL,
    existing_debt_inr REAL,
    monthly_income_inr REAL,
    monthly_debt_obligations_inr REAL,
    debt_to_income_ratio REAL,
    loan_to_annual_income_ratio REAL,
    credit_utilization_ratio REAL,
    default_flag INTEGER,
    loan_status TEXT,
    ead_inr_synthetic REAL,
    recovery_amount_inr_synthetic REAL,
    lgd_synthetic REAL,
    annual_income_inr REAL,
    debt_to_income_ratio_original REAL,
    FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
);

CREATE TABLE IF NOT EXISTS macroeconomic (
    month TEXT PRIMARY KEY,
    india_gdp_growth_pct_synthetic REAL,
    india_cpi_inflation_pct_synthetic REAL,
    unemployment_rate_pct_synthetic REAL,
    policy_rate_pct_synthetic REAL
);

CREATE TABLE IF NOT EXISTS repayments (
    loan_id TEXT NOT NULL,
    installment_number INTEGER NOT NULL,
    due_date TEXT,
    scheduled_installment_inr REAL,
    amount_paid_inr REAL,
    days_past_due INTEGER,
    payment_status TEXT,
    outstanding_balance_inr REAL,
    PRIMARY KEY (loan_id, installment_number),
    FOREIGN KEY (loan_id) REFERENCES loans(loan_id)
);

SELECT name
FROM sqlite_master
WHERE type = 'table'
ORDER BY name;