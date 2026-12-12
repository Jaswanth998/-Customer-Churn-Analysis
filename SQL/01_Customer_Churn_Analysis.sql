-- CUSTOMER CHURN ANALYSIS

CREATE DATABASE customer_churn;

USE customer_churn;

SELECT DATABASE();



USE customer_churn;

-- Total customer records
SELECT COUNT(*) AS Total_Customers
FROM customer_churn_cleaned;

-- View sample records
SELECT *
FROM customer_churn_cleaned
LIMIT 10;

-- Check table structure
DESCRIBE customer_churn_cleaned;




-- STEP 12: OVERALL CUSTOMER CHURN ANALYSIS

SELECT
    Churn,
    COUNT(*) AS Customer_Count,
    ROUND(
        COUNT(*) * 100.0 / (SELECT COUNT(*) FROM customer_churn_cleaned),
        2
    ) AS Percentage
FROM customer_churn_cleaned
GROUP BY Churn;




-- STEP 13: CHURN BY CONTRACT TYPE

SELECT
    Contract,
    COUNT(*) AS Total_Customers,
    SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) AS Churned_Customers,
    ROUND(
        SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) * 100.0
        / COUNT(*),
        2
    ) AS Churn_Rate
FROM customer_churn_cleaned
GROUP BY Contract
ORDER BY Churn_Rate DESC;







-- STEP 14: CHURN BY PAYMENT METHOD

SELECT
    PaymentMethod,
    COUNT(*) AS Total_Customers,
    SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) AS Churned_Customers,
    ROUND(
        SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) * 100.0
        / COUNT(*),
        2
    ) AS Churn_Rate
FROM customer_churn_cleaned
GROUP BY PaymentMethod
ORDER BY Churn_Rate DESC;



-- STEP 15: CHURN BY TENURE GROUP

SELECT
    TenureGroup,
    COUNT(*) AS Total_Customers,
    SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) AS Churned_Customers,
    ROUND(
        SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) * 100.0
        / COUNT(*),
        2
    ) AS Churn_Rate
FROM customer_churn_cleaned
GROUP BY TenureGroup
ORDER BY Churn_Rate DESC;




-- STEP 16: CHURN BY INTERNET SERVICE

SELECT
    InternetService,
    COUNT(*) AS Total_Customers,
    SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) AS Churned_Customers,
    ROUND(
        SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) * 100.0
        / COUNT(*),
        2
    ) AS Churn_Rate
FROM customer_churn_cleaned
GROUP BY InternetService
ORDER BY Churn_Rate DESC;




-- STEP 17: CHURN BY ONLINE SECURITY

SELECT
    OnlineSecurity,
    COUNT(*) AS Total_Customers,
    SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) AS Churned_Customers,
    ROUND(
        SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) * 100.0
        / COUNT(*),
        2
    ) AS Churn_Rate
FROM customer_churn_cleaned
GROUP BY OnlineSecurity
ORDER BY Churn_Rate DESC;





-- STEP 18: CHURN BY TECH SUPPORT

SELECT
    TechSupport,
    COUNT(*) AS Total_Customers,
    SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) AS Churned_Customers,
    ROUND(
        SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) * 100.0
        / COUNT(*),
        2
    ) AS Churn_Rate
FROM customer_churn_cleaned
GROUP BY TechSupport
ORDER BY Churn_Rate DESC;




-- STEP 19: CHURN BY PAPERLESS BILLING

SELECT
    PaperlessBilling,
    COUNT(*) AS Total_Customers,
    SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) AS Churned_Customers,
    ROUND(
        SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) * 100.0
        / COUNT(*),
        2
    ) AS Churn_Rate
FROM customer_churn_cleaned
GROUP BY PaperlessBilling
ORDER BY Churn_Rate DESC;





-- STEP: CUSTOMER CHURN BY SENIOR CITIZEN

SELECT
    SeniorCitizen,
    COUNT(*) AS Total_Customers,
    SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) AS Churned_Customers,
    ROUND(
        SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) * 100.0
        / COUNT(*),
        2
    ) AS Churn_Rate
FROM customer_churn_cleaned
GROUP BY SeniorCitizen
ORDER BY Churn_Rate DESC;






-- STEP: CUSTOMER CHURN BY PARTNER STATUS

SELECT
    Partner,
    COUNT(*) AS Total_Customers,
    SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) AS Churned_Customers,
    ROUND(
        SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) * 100.0
        / COUNT(*),
        2
    ) AS Churn_Rate
FROM customer_churn_cleaned
GROUP BY Partner
ORDER BY Churn_Rate DESC;




-- STEP: CUSTOMER CHURN BY DEPENDENTS

SELECT
    Dependents,
    COUNT(*) AS Total_Customers,
    SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) AS Churned_Customers,
    ROUND(
        SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) * 100.0
        / COUNT(*),
        2
    ) AS Churn_Rate
FROM customer_churn_cleaned
GROUP BY Dependents
ORDER BY Churn_Rate DESC;





-- STEP: CUSTOMER CHURN BY PHONE SERVICE

SELECT
    PhoneService,
    COUNT(*) AS Total_Customers,
    SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) AS Churned_Customers,
    ROUND(
        SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) * 100.0
        / COUNT(*),
        2
    ) AS Churn_Rate
FROM customer_churn_cleaned
GROUP BY PhoneService
ORDER BY Churn_Rate DESC;





-- STEP: CUSTOMER CHURN BY MULTIPLE LINES

SELECT
    MultipleLines,
    COUNT(*) AS Total_Customers,
    SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) AS Churned_Customers,
    ROUND(
        SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) * 100.0
        / COUNT(*),
        2
    ) AS Churn_Rate
FROM customer_churn_cleaned
GROUP BY MultipleLines
ORDER BY Churn_Rate DESC;





-- STEP: CUSTOMER CHURN BY ONLINE BACKUP

SELECT
    OnlineBackup,
    COUNT(*) AS Total_Customers,
    SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) AS Churned_Customers,
    ROUND(
        SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) * 100.0
        / COUNT(*),
        2
    ) AS Churn_Rate
FROM customer_churn_cleaned
GROUP BY OnlineBackup
ORDER BY Churn_Rate DESC;





-- STEP: CUSTOMER CHURN BY DEVICE PROTECTION

SELECT
    DeviceProtection,
    COUNT(*) AS Total_Customers,
    SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) AS Churned_Customers,
    ROUND(
        SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) * 100.0
        / COUNT(*),
        2
    ) AS Churn_Rate
FROM customer_churn_cleaned
GROUP BY DeviceProtection
ORDER BY Churn_Rate DESC;





-- STEP: CUSTOMER CHURN BY STREAMING TV

SELECT
    StreamingTV,
    COUNT(*) AS Total_Customers,
    SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) AS Churned_Customers,
    ROUND(
        SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) * 100.0
        / COUNT(*),
        2
    ) AS Churn_Rate
FROM customer_churn_cleaned
GROUP BY StreamingTV
ORDER BY Churn_Rate DESC;




-- STEP: CHURN BY STREAMING MOVIES

SELECT
    StreamingMovies,
    COUNT(*) AS Total_Customers,
    SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) AS Churned_Customers,
    ROUND(
        SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) * 100.0
        / COUNT(*),
        2
    ) AS Churn_Rate
FROM customer_churn_cleaned
GROUP BY StreamingMovies
ORDER BY Churn_Rate DESC;





-- STEP: CHURN ANALYSIS BY MONTHLY CHARGES

SELECT
    CASE
        WHEN MonthlyCharges < 35 THEN 'Low Charges'
        WHEN MonthlyCharges BETWEEN 35 AND 70 THEN 'Medium Charges'
        ELSE 'High Charges'
    END AS Charge_Group,

    COUNT(*) AS Total_Customers,

    SUM(CASE
        WHEN Churn = 'Yes' THEN 1
        ELSE 0
    END) AS Churned_Customers,

    ROUND(
        SUM(CASE
            WHEN Churn = 'Yes' THEN 1
            ELSE 0
        END) * 100.0 / COUNT(*),
        2
    ) AS Churn_Rate

FROM customer_churn_cleaned

GROUP BY Charge_Group
ORDER BY Churn_Rate DESC;




-- CHURN ANALYSIS BY TOTAL CHARGES

SELECT
    CASE
        WHEN TotalCharges < 1000 THEN 'Low Total Charges'
        WHEN TotalCharges BETWEEN 1000 AND 3000 THEN 'Medium Total Charges'
        ELSE 'High Total Charges'
    END AS Total_Charge_Group,

    COUNT(*) AS Total_Customers,

    SUM(CASE
        WHEN Churn = 'Yes' THEN 1
        ELSE 0
    END) AS Churned_Customers,

    ROUND(
        SUM(CASE
            WHEN Churn = 'Yes' THEN 1
            ELSE 0
        END) * 100.0 / COUNT(*),
        2
    ) AS Churn_Rate

FROM customer_churn_cleaned
GROUP BY Total_Charge_Group
ORDER BY Churn_Rate DESC;




-- CHURN ANALYSIS BY CUSTOMER TENURE

SELECT
    TenureGroup,
    COUNT(*) AS Total_Customers,

    SUM(
        CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END
    ) AS Churned_Customers,

    ROUND(
        SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END)
        * 100.0 / COUNT(*),
        2
    ) AS Churn_Rate

FROM customer_churn_cleaned
GROUP BY TenureGroup
ORDER BY Churn_Rate DESC;



-- MONTHLY REVENUE LOST DUE TO CHURN

SELECT
    COUNT(*) AS Total_Customers,

    ROUND(SUM(MonthlyCharges), 2) AS Total_Monthly_Revenue,

    ROUND(
        SUM(CASE
            WHEN Churn = 'Yes' THEN MonthlyCharges
            ELSE 0
        END), 2
    ) AS Lost_Monthly_Revenue,

    ROUND(
        SUM(CASE
            WHEN Churn = 'Yes' THEN MonthlyCharges
            ELSE 0
        END) * 100.0 / SUM(MonthlyCharges),
        2
    ) AS Revenue_Loss_Percentage

FROM customer_churn_cleaned;






-- HIGH-RISK CUSTOMER SEGMENTS

SELECT
    Contract,
    InternetService,
    PaymentMethod,

    COUNT(*) AS Total_Customers,

    SUM(
        CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END
    ) AS Churned_Customers,

    ROUND(
        SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END)
        * 100.0 / COUNT(*),
        2
    ) AS Churn_Rate

FROM customer_churn_cleaned

GROUP BY
    Contract,
    InternetService,
    PaymentMethod

HAVING COUNT(*) >= 30

ORDER BY Churn_Rate DESC
LIMIT 20;




-- RANK CUSTOMER SEGMENTS BY CHURN RATE

WITH SegmentAnalysis AS (
    SELECT
        Contract,
        COUNT(*) AS Total_Customers,

        SUM(
            CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END
        ) AS Churned_Customers,

        ROUND(
            SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END)
            * 100.0 / COUNT(*),
            2
        ) AS Churn_Rate

    FROM customer_churn_cleaned
    GROUP BY Contract
)

SELECT
    *,
    RANK() OVER (ORDER BY Churn_Rate DESC) AS Churn_Rank
FROM SegmentAnalysis;






USE customer_churn;

WITH CustomerAnalysis AS (
    SELECT
        Contract,
        COUNT(*) AS Total_Customers,
        SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) AS Churned_Customers,
        ROUND(
            SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) * 100.0 / COUNT(*),
            2
        ) AS Churn_Rate
    FROM customer_churn_cleaned
    GROUP BY Contract
)
SELECT
    Contract,
    Total_Customers,
    Churned_Customers,
    Churn_Rate,
    RANK() OVER (ORDER BY Churn_Rate DESC) AS Churn_Rank,
    DENSE_RANK() OVER (ORDER BY Churn_Rate DESC) AS Dense_Churn_Rank,
    ROW_NUMBER() OVER (ORDER BY Churn_Rate DESC) AS Row_Num
FROM CustomerAnalysis;



USE customer_churn;

CREATE OR REPLACE VIEW vw_contract_churn AS
SELECT
    Contract,
    COUNT(*) AS Total_Customers,
    SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) AS Churned_Customers,
    ROUND(
        SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END)
        * 100.0 / COUNT(*), 2
    ) AS Churn_Rate
FROM customer_churn_cleaned






-- FINAL STEP: CUSTOMER CHURN KPI SUMMARY

SELECT
    COUNT(*) AS Total_Customers,

    SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END)
        AS Churned_Customers,

    SUM(CASE WHEN Churn = 'No' THEN 1 ELSE 0 END)
        AS Retained_Customers,

    ROUND(
        SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END)
        * 100.0 / COUNT(*), 2
    ) AS Churn_Rate,

    ROUND(AVG(MonthlyCharges), 2)
        AS Average_Monthly_Charges,

    ROUND(SUM(MonthlyCharges), 2)
        AS Total_Monthly_Revenue,

    ROUND(
        SUM(CASE WHEN Churn = 'Yes' THEN MonthlyCharges ELSE 0 END), 2
    ) AS Lost_Monthly_Revenue

FROM customer_churn_cleaned;