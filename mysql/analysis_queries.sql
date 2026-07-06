-- Total customers
SELECT COUNT(*) AS total_customers
FROM customers;

-- Churn distribution
SELECT Churn,
COUNT(*) AS total
FROM customers
GROUP BY Churn;

-- Gender distribution
SELECT gender,
COUNT(*) AS total
FROM customers
GROUP BY gender;

-- Contract distribution
SELECT Contract,
COUNT(*) AS total
FROM customers
GROUP BY Contract;

-- Contract vs Churn
SELECT Contract,
       Churn,
       COUNT(*) AS total
FROM customers
GROUP BY Contract, Churn;

-- Internet Service
SELECT InternetService,
       COUNT(*) AS total
FROM customers
GROUP BY InternetService;

-- Payment Method
SELECT PaymentMethod,
       COUNT(*) AS total
FROM customers
GROUP BY PaymentMethod;

-- Average Monthly Charge
SELECT AVG(MonthlyCharges)
FROM customers;

-- Total Revenue
SELECT SUM(MonthlyCharges)
FROM customers;

-- Average Tenure
SELECT AVG(tenure)
FROM customers;