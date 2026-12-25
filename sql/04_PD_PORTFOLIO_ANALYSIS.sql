-- =====================================================
-- QUERY 1: OVERALL PORTFOLIO PD AND EXPECTED LOSS
-- =====================================================

SELECT
    COUNT(p.loan_id) AS total_loans,

    ROUND(AVG(p.predicted_pd) * 100, 2)
        AS average_predicted_pd_pct,

    SUM(p.predicted_default_flag)
        AS predicted_default_loans,

    COUNT(p.loan_id) - SUM(p.predicted_default_flag)
        AS predicted_non_default_loans,

    ROUND(SUM(l.ead_inr_synthetic), 2)
        AS total_portfolio_exposure_inr,

    ROUND(
        SUM(
            p.predicted_pd *
            l.ead_inr_synthetic *
            0.70
        ),
        2
    ) AS illustrative_expected_loss_inr

FROM pd_predictions p

JOIN loans l
    ON p.loan_id = l.loan_id;


-- =====================================================
-- QUERY 2: EXPOSURE AND EXPECTED LOSS BY RISK CATEGORY
-- =====================================================

SELECT
    p.risk_category,

    COUNT(p.loan_id) AS total_loans,

    ROUND(AVG(p.predicted_pd) * 100, 2)
        AS average_predicted_pd_pct,

    ROUND(SUM(l.ead_inr_synthetic), 2)
        AS total_exposure_inr,

    ROUND(
        SUM(
            p.predicted_pd *
            l.ead_inr_synthetic *
            0.70
        ),
        2
    ) AS illustrative_expected_loss_inr

FROM pd_predictions p

JOIN loans l
    ON p.loan_id = l.loan_id

GROUP BY p.risk_category

ORDER BY
    CASE p.risk_category
        WHEN 'High Risk' THEN 1
        WHEN 'Medium Risk' THEN 2
        WHEN 'Low Risk' THEN 3
    END;

-- =====================================================
-- QUERY 3: PREDICTED RISK BY LOAN PURPOSE
-- =====================================================

SELECT
    l.loan_purpose,

    COUNT(p.loan_id) AS total_loans,

    ROUND(AVG(p.predicted_pd) * 100, 2)
        AS average_predicted_pd_pct,

    ROUND(SUM(l.ead_inr_synthetic), 2)
        AS total_exposure_inr,

    ROUND(
        SUM(
            p.predicted_pd *
            l.ead_inr_synthetic *
            0.70
        ),
        2
    ) AS illustrative_expected_loss_inr

FROM pd_predictions p

JOIN loans l
    ON p.loan_id = l.loan_id

GROUP BY l.loan_purpose

ORDER BY average_predicted_pd_pct DESC;

-- =====================================================
-- QUERY 4: PREDICTED RISK BY LOAN GRADE
-- =====================================================

SELECT
    l.loan_grade,

    COUNT(p.loan_id) AS total_loans,

    ROUND(AVG(p.predicted_pd) * 100, 2)
        AS average_predicted_pd_pct,

    ROUND(SUM(l.ead_inr_synthetic), 2)
        AS total_exposure_inr,

    ROUND(
        SUM(
            p.predicted_pd *
            l.ead_inr_synthetic *
            0.70
        ),
        2
    ) AS illustrative_expected_loss_inr

FROM pd_predictions p

JOIN loans l
    ON p.loan_id = l.loan_id

GROUP BY l.loan_grade

ORDER BY average_predicted_pd_pct DESC;

-- =====================================================
-- QUERY 5: TOP 20 HIGHEST-RISK LOANS
-- =====================================================

SELECT
    p.loan_id,
    p.customer_id,
    l.loan_grade,
    l.loan_purpose,

    ROUND(p.predicted_pd * 100, 2)
        AS predicted_pd_pct,

    ROUND(l.ead_inr_synthetic, 2)
        AS exposure_inr,

    ROUND(
        p.predicted_pd *
        l.ead_inr_synthetic *
        0.70,
        2
    ) AS illustrative_expected_loss_inr,

    p.risk_category

FROM pd_predictions p

JOIN loans l
    ON p.loan_id = l.loan_id

ORDER BY p.predicted_pd DESC

LIMIT 20;

-- =====================================================
-- QUERY 6: CHECK MISSING LGD VALUES
-- =====================================================

SELECT
    COUNT(*) AS total_loans,
    SUM(
        CASE
            WHEN lgd_synthetic IS NULL THEN 1
            ELSE 0
        END
    ) AS missing_lgd_count,
    SUM(
        CASE
            WHEN ead_inr_synthetic IS NULL THEN 1
            ELSE 0
        END
    ) AS missing_ead_count
FROM loans;

-- =====================================================
-- QUERY 7: LGD AVAILABILITY BY ACTUAL DEFAULT STATUS
-- =====================================================

SELECT
    default_flag,
    COUNT(*) AS total_loans,
    SUM(
        CASE
            WHEN lgd_synthetic IS NOT NULL THEN 1
            ELSE 0
        END
    ) AS available_lgd_count,
    SUM(
        CASE
            WHEN lgd_synthetic IS NULL THEN 1
            ELSE 0
        END
    ) AS missing_lgd_count
FROM loans
GROUP BY default_flag
ORDER BY default_flag;

SELECT
    ROUND(AVG(lgd_synthetic) * 100, 2) AS average_observed_lgd_pct,
    ROUND(MIN(lgd_synthetic) * 100, 2) AS minimum_lgd_pct,
    ROUND(MAX(lgd_synthetic) * 100, 2) AS maximum_lgd_pct
FROM loans
WHERE default_flag = 1;