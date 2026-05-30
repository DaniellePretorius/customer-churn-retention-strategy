# Customer Churn Analysis & Retention Strategy

## Executive Summary

Analysed 7,043 customer records to identify drivers of customer churn and quantify revenue at risk. Using Python, SQL, and Tableau, the analysis found that month-to-month customers, first-year customers, and electronic check users exhibited the highest churn rates. Approximately $139K in monthly revenue was identified as being at risk.

## Executive Dashboard

![Customer Churn Dashboard](dashboard/screenshots/tableau_dashboard.png)

---

## Business Problem

Customer churn reduces recurring revenue and increases customer acquisition pressure. This project investigates which customer groups are most likely to churn and where retention efforts should be prioritised.

## Tools Used

- Python (Pandas, NumPy, Matplotlib, Seaborn)
- SQL
- Tableau Public

---

## Key Findings

| Finding | Insight |
|----------|----------|
| Contract Type | Month-to-month customers churn at 43% vs 3% for two-year contracts |
| Customer Tenure | Customers within their first year churn at 47% |
| Payment Method | Electronic check customers exhibit the highest churn |
| Revenue Risk | New month-to-month customers represent the largest concentration of revenue risk |

---

## Recommendations

### 1. Annual Contract Conversion Programme

Introduce targeted incentives to migrate customers from month-to-month contracts to annual contracts.

### 2. First-Year Onboarding Programme

Implement structured onboarding and engagement initiatives during the first 12 months of the customer lifecycle.

### 3. High-Risk Retention Campaigns

Target customers exhibiting churn-risk characteristics with proactive retention interventions.

### 4. Payment Experience Improvements

Review billing processes and payment workflows to reduce customer friction.

---

## Repository Structure

```text
customer-churn-retention-strategy/

├── data/
├── sql/
├── dashboard/
├── presentation/
├── customer_churn_analysis.py
├── requirements.txt
└── README.md
```

---

## Business Impact

This project demonstrates how customer data can be transformed into actionable business insights, helping organisations prioritise retention initiatives, reduce churn, and protect recurring revenue.