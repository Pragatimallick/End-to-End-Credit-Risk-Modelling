-- 1. Overall Portfolio Summary

SELECT
    COUNT(loan_id) AS total_loans,
    COUNT(DISTINCT customer_id) AS total_customers,
    SUM(loan_amount_inr) AS total_loan_amount_inr,
    SUM(ead_inr_synthetic) AS total_exposure_inr,
    AVG(loan_amount_inr) AS average_loan_amount_inr
FROM loans;

-- 2. Default Analysis

SELECT
    COUNT(*) AS total_loans,
    SUM(default_flag) AS defaulted_loans,
    COUNT(*) - SUM(default_flag) AS non_defaulted_loans,
    ROUND(AVG(default_flag) * 100, 2) AS default_rate_pct
FROM loans;

-- 3. Default Rate by Loan Purpose

SELECT
    loan_purpose,
    COUNT(*) AS total_loans,
    SUM(default_flag) AS defaulted_loans,
    ROUND(AVG(default_flag) * 100, 2) AS default_rate_pct
FROM loans
GROUP BY loan_purpose
ORDER BY default_rate_pct DESC;

-- 4. Default Rate by Loan Grade

SELECT
    loan_grade,
    COUNT(*) AS total_loans,
    SUM(default_flag) AS defaulted_loans,
    ROUND(AVG(default_flag) * 100, 2) AS default_rate_pct
FROM loans
GROUP BY loan_grade
ORDER BY default_rate_pct DESC;

-- 5. Default Rate by Employment Type

SELECT
    c.employment_type,
    COUNT(l.loan_id) AS total_loans,
    SUM(l.default_flag) AS defaulted_loans,
    ROUND(AVG(l.default_flag) * 100, 2) AS default_rate_pct
FROM loans l
JOIN customers c
    ON l.customer_id = c.customer_id
GROUP BY c.employment_type
ORDER BY default_rate_pct DESC;

-- 6. Exposure by Loan Grade

SELECT
    loan_grade,
    COUNT(loan_id) AS total_loans,
    ROUND(SUM(ead_inr_synthetic), 2) AS total_exposure_inr,
    ROUND(AVG(ead_inr_synthetic), 2) AS average_exposure_inr
FROM loans
GROUP BY loan_grade
ORDER BY total_exposure_inr DESC;

-- 7. Expected Loss by Loan Grade

SELECT
    loan_grade,
    COUNT(loan_id) AS total_loans,
    ROUND(SUM(ead_inr_synthetic), 2) AS total_exposure_inr,
    ROUND(SUM(
        ead_inr_synthetic *
        default_flag *
        lgd_synthetic
    ), 2) AS realised_default_loss_proxy_inr
FROM loans
GROUP BY loan_grade
ORDER BY realised_default_loss_proxy_inr DESC;

-- 8. Recovery and LGD Analysis

SELECT
    loan_grade,
    COUNT(*) AS defaulted_loans,
    ROUND(AVG(recovery_amount_inr_synthetic), 2) AS average_recovery_inr,
    ROUND(AVG(lgd_synthetic) * 100, 2) AS average_lgd_pct,
    ROUND(AVG(
        recovery_amount_inr_synthetic /
        NULLIF(ead_inr_synthetic, 0)
    ) * 100, 2) AS average_recovery_rate_pct
FROM loans
WHERE default_flag = 1
GROUP BY loan_grade
ORDER BY average_lgd_pct DESC;

-- 9. Portfolio Risk by Origination Year

SELECT
    SUBSTR(loan_origination_date, 1, 4) AS origination_year,
    COUNT(*) AS total_loans,
    SUM(default_flag) AS defaulted_loans,
    ROUND(AVG(default_flag) * 100, 2) AS default_rate_pct,
    ROUND(SUM(ead_inr_synthetic), 2) AS total_exposure_inr
FROM loans
GROUP BY SUBSTR(loan_origination_date, 1, 4)
ORDER BY origination_year;

-- 10. Default Rate by Annual Income Group

SELECT
    CASE
        WHEN c.annual_income_inr < 300000 THEN 'Low Income'
        WHEN c.annual_income_inr < 600000 THEN 'Lower Middle Income'
        WHEN c.annual_income_inr < 1200000 THEN 'Middle Income'
        ELSE 'High Income'
    END AS income_group,
    COUNT(l.loan_id) AS total_loans,
    SUM(l.default_flag) AS defaulted_loans,
    ROUND(AVG(l.default_flag) * 100, 2) AS default_rate_pct
FROM loans l
JOIN customers c
    ON l.customer_id = c.customer_id
GROUP BY income_group
ORDER BY default_rate_pct DESC;

-- 11. Default Rate by DTI Group

SELECT
    CASE
        WHEN debt_to_income_ratio < 0.20 THEN 'Low DTI'
        WHEN debt_to_income_ratio < 0.35 THEN 'Moderate DTI'
        WHEN debt_to_income_ratio < 0.50 THEN 'High DTI'
        ELSE 'Very High DTI'
    END AS dti_group,
    COUNT(*) AS total_loans,
    SUM(default_flag) AS defaulted_loans,
    ROUND(AVG(default_flag) * 100, 2) AS default_rate_pct
FROM loans
GROUP BY dti_group
ORDER BY default_rate_pct DESC;

-- 12. Default Rate by Credit Utilisation

SELECT
    CASE
        WHEN credit_utilization_ratio < 0.30 THEN 'Low Utilisation'
        WHEN credit_utilization_ratio < 0.60 THEN 'Moderate Utilisation'
        WHEN credit_utilization_ratio < 0.80 THEN 'High Utilisation'
        ELSE 'Very High Utilisation'
    END AS utilisation_group,
    COUNT(*) AS total_loans,
    SUM(default_flag) AS defaulted_loans,
    ROUND(AVG(default_flag) * 100, 2) AS default_rate_pct
FROM loans
GROUP BY utilisation_group
ORDER BY default_rate_pct DESC;

-- 13. Default Rate by Previous Default History

SELECT
    prior_default_flag,
    COUNT(*) AS total_loans,
    SUM(default_flag) AS defaulted_loans,
    ROUND(AVG(default_flag) * 100, 2) AS default_rate_pct
FROM loans
GROUP BY prior_default_flag
ORDER BY prior_default_flag DESC;

-- 14. Default Rate by Credit History Length

SELECT
    CASE
        WHEN credit_history_years < 2 THEN 'Less than 2 Years'
        WHEN credit_history_years < 5 THEN '2–5 Years'
        WHEN credit_history_years < 10 THEN '5–10 Years'
        ELSE '10+ Years'
    END AS credit_history_group,
    COUNT(*) AS total_loans,
    SUM(default_flag) AS defaulted_loans,
    ROUND(AVG(default_flag) * 100, 2) AS default_rate_pct
FROM loans
GROUP BY credit_history_group
ORDER BY default_rate_pct DESC;

-- 15. Portfolio Exposure and Default Rate by Loan Purpose

SELECT
    loan_purpose,
    COUNT(*) AS total_loans,
    SUM(default_flag) AS defaulted_loans,
    ROUND(AVG(default_flag) * 100, 2) AS default_rate_pct,
    ROUND(SUM(ead_inr_synthetic), 2) AS total_exposure_inr,
    ROUND(AVG(ead_inr_synthetic), 2) AS average_exposure_inr
FROM loans
GROUP BY loan_purpose
ORDER BY total_exposure_inr DESC;

-- 16. Repayment Performance by Payment Status

SELECT
    payment_status,
    COUNT(*) AS total_repayments,
    ROUND(SUM(scheduled_installment_inr), 2) AS total_scheduled_inr,
    ROUND(SUM(amount_paid_inr), 2) AS total_paid_inr,
    ROUND(AVG(days_past_due), 2) AS average_days_past_due
FROM repayments
GROUP BY payment_status
ORDER BY total_repayments DESC;

-- 17. Repayment Delinquency Analysis

SELECT
    CASE
        WHEN days_past_due = 0 THEN 'On Time'
        WHEN days_past_due BETWEEN 1 AND 30 THEN '1–30 Days'
        WHEN days_past_due BETWEEN 31 AND 60 THEN '31–60 Days'
        WHEN days_past_due BETWEEN 61 AND 90 THEN '61–90 Days'
        ELSE '90+ Days'
    END AS delinquency_bucket,
    COUNT(*) AS total_repayments,
    ROUND(AVG(days_past_due), 2) AS average_days_past_due,
    ROUND(SUM(scheduled_installment_inr - amount_paid_inr), 2) AS unpaid_amount_inr
FROM repayments
GROUP BY delinquency_bucket
ORDER BY average_days_past_due;

-- 18. Repayment Performance by Loan Grade

SELECT
    l.loan_grade,
    COUNT(r.loan_id) AS total_repayments,
    ROUND(AVG(r.days_past_due), 2) AS average_days_past_due,
    ROUND(
        SUM(r.scheduled_installment_inr - r.amount_paid_inr),
        2
    ) AS total_unpaid_amount_inr
FROM repayments r
JOIN loans l
    ON r.loan_id = l.loan_id
GROUP BY l.loan_grade
ORDER BY total_unpaid_amount_inr DESC;

-- 19. Customer-Level Loan Portfolio Risk

SELECT
    customer_id,
    COUNT(loan_id) AS total_loans,
    SUM(default_flag) AS defaulted_loans,
    ROUND(SUM(ead_inr_synthetic), 2) AS total_exposure_inr,
    ROUND(AVG(default_flag) * 100, 2) AS default_rate_pct
FROM loans
GROUP BY customer_id
HAVING COUNT(loan_id) > 1
ORDER BY total_exposure_inr DESC
LIMIT 20;

-- 20. Overall Portfolio Credit Risk Summary

SELECT
    COUNT(*) AS total_loans,
    SUM(default_flag) AS defaulted_loans,

    ROUND(SUM(ead_inr_synthetic), 2)
        AS total_exposure_inr,

    ROUND(
        SUM(ead_inr_synthetic * default_flag),
        2
    ) AS defaulted_exposure_proxy_inr,

    ROUND(
        SUM(recovery_amount_inr_synthetic * default_flag),
        2
    ) AS total_recovery_inr,

    ROUND(
        SUM(ead_inr_synthetic * lgd_synthetic * default_flag),
        2
    ) AS realised_default_loss_proxy_inr,

    ROUND(AVG(default_flag) * 100, 2)
        AS default_rate_pct

FROM loans;