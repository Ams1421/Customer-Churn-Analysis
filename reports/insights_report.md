# Customer Churn Analysis Report

## Project Overview

This project analyzes customer churn patterns in a telecom company using Python, MySQL, Machine Learning, and Power BI. The objective is to identify factors contributing to customer churn and provide actionable business insights.

---

# Dataset Information

- Dataset: Telco Customer Churn
- Total Customers: 7032
- Features: 21
- Churn Customers: 1869
- Non-Churn Customers: 5163

---

# Tools and Technologies

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- MySQL
- Power BI

---

# Data Cleaning

The following preprocessing steps were performed:

- Removed missing values
- Converted TotalCharges to numeric format
- Removed duplicate records
- Encoded categorical variables
- Prepared data for machine learning

Final dataset size:

```
7032 rows × 21 columns
```

---

# Exploratory Data Analysis

## Customer Distribution

| Category | Count |
|----------|-------|
| Total Customers | 7032 |
| Churn Customers | 1869 |
| Non-Churn Customers | 5163 |

Churn Rate:

```
26.58%
```

---

## Contract Analysis

| Contract Type | Customers |
|--------------|----------|
| Month-to-month | 3875 |
| One Year | 1472 |
| Two Year | 1685 |

### Observation

Customers with month-to-month contracts have significantly higher churn rates compared to long-term contract customers.

---

## Internet Service Analysis

| Service | Customers |
|---------|----------|
| Fiber Optic | 3096 |
| DSL | 2416 |
| No Internet | 1520 |

### Observation

Fiber optic users represent the largest customer segment.

---

## Payment Method Analysis

| Payment Method | Customers |
|---------------|----------|
| Electronic Check | 2365 |
| Mailed Check | 1604 |
| Bank Transfer | 1542 |
| Credit Card | 1521 |

### Observation

Electronic check is the most frequently used payment method.

---

## Monthly Charges Analysis

Average Monthly Charges:

```
64.80
```

### Observation

Customers who churn generally have higher monthly charges.

---

# SQL Analysis

The following SQL operations were performed:

- Customer count analysis
- Churn distribution analysis
- Contract analysis
- Revenue analysis
- Payment method analysis
- Customer segmentation

---

# Machine Learning Model

Algorithm Used:

```
Random Forest Classifier
```

Results:

| Metric | Value |
|--------|-------|
| Accuracy | 79.25% |
| Precision | 83% |
| Recall | 90% |
| F1 Score | 86% |

---

# Power BI Dashboard

The dashboard includes:

- KPI Cards
- Customer Churn Analysis
- Contract Analysis
- Internet Service Analysis
- Payment Method Analysis
- Revenue Analysis

---

# Key Business Insights

### Insight 1
Month-to-month customers have the highest churn rate.

### Insight 2
Customers with higher monthly charges are more likely to churn.

### Insight 3
Fiber optic customers constitute the largest customer segment.

### Insight 4
Electronic check is the dominant payment method.

### Insight 5
Long-term contracts significantly reduce customer churn.

---

# Recommendations

- Encourage customers to switch to yearly contracts.
- Provide discounts for long-term subscriptions.
- Improve customer retention programs for high-value customers.
- Analyze pricing strategies for customers with high monthly charges.
- Develop targeted retention campaigns.

---

# Conclusion

The Customer Churn Analysis project successfully identified major factors contributing to customer churn using Python, SQL, Machine Learning, and Power BI. The project demonstrates end-to-end data analysis, visualization, business intelligence, and predictive analytics skills.