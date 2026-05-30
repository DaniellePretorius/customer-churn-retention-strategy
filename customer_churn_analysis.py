# Customer Churn Analysis & Retention Strategy

# 1. Import libraries
import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Optional display settings
pd.set_option("display.max_columns", None)
sns.set_theme(style="whitegrid")

# Create output folders if they do not already exist
os.makedirs("data", exist_ok=True)
os.makedirs("data/processed", exist_ok=True)
os.makedirs("dashboard", exist_ok=True)
os.makedirs("dashboard/screenshots", exist_ok=True)


# 2. Load dataset
df = pd.read_csv("WA_Fn-UseC_-Telco-Customer-Churn.csv")



# 3. Inspect dataset
print(df.head())
print(df.info())
print(df.isnull().sum())
print(df.describe())


# 4. Clean TotalCharges
df["TotalCharges"] = pd.to_numeric(df["TotalCharges"], errors="coerce")
df["TotalCharges"] = df["TotalCharges"].fillna(0)


# 5. Clean churn variable
df["ChurnFlag"] = df["Churn"].map({"Yes": 1, "No": 0})


# 6. Create tenure groups
def tenure_group(months):
    if months <= 12:
        return "0-12 months"
    elif months <= 24:
        return "13-24 months"
    elif months <= 48:
        return "25-48 months"
    else:
        return "49+ months"

df["TenureGroup"] = df["tenure"].apply(tenure_group)


# 7. Create customer segments
median_monthly_charge = df["MonthlyCharges"].median()

def customer_segment(row):
    if row["tenure"] <= 12 and row["Contract"] == "Month-to-month":
        return "New Month-to-Month"
    elif row["MonthlyCharges"] > median_monthly_charge and row["Contract"] == "Month-to-month":
        return "High-Value At-Risk"
    elif row["Contract"] in ["One year", "Two year"]:
        return "Contracted Loyalist"
    else:
        return "Standard Customer"

df["CustomerSegment"] = df.apply(customer_segment, axis=1)


# 8. Save cleaned dataset
df.to_csv("data/processed/telco_churn_clean.csv", index=False)

# 9. Create data dictionary
data_dictionary = pd.DataFrame({
    "Column": df.columns,
    "Description": [
        "Unique customer identifier",
        "Customer gender",
        "Whether the customer is a senior citizen",
        "Whether the customer has a partner",
        "Whether the customer has dependents",
        "Number of months the customer has stayed with the company",
        "Whether the customer has phone service",
        "Whether the customer has multiple phone lines",
        "Type of internet service",
        "Whether the customer has online security",
        "Whether the customer has online backup",
        "Whether the customer has device protection",
        "Whether the customer has tech support",
        "Whether the customer has streaming TV",
        "Whether the customer has streaming movies",
        "Customer contract type",
        "Whether the customer uses paperless billing",
        "Customer payment method",
        "Monthly amount charged to the customer",
        "Total amount charged to the customer",
        "Whether the customer churned",
        "Binary churn variable: 1 = churned, 0 = retained",
        "Grouped tenure category",
        "Business customer segment"
    ]
})

data_dictionary.to_csv("data/data_dictionary.csv", index=False)


# 10. Overall churn summary
total_customers = len(df)
churned_customers = df["ChurnFlag"].sum()
churn_rate = df["ChurnFlag"].mean() * 100
monthly_revenue = df["MonthlyCharges"].sum()
monthly_revenue_lost = df.loc[df["Churn"] == "Yes", "MonthlyCharges"].sum()

print("Total customers:", total_customers)
print("Churned customers:", churned_customers)
print("Churn rate:", round(churn_rate, 2), "%")
print("Monthly revenue:", round(monthly_revenue, 2))
print("Monthly revenue lost through churn:", round(monthly_revenue_lost, 2))


# 11. Churn distribution
churn_distribution = df["Churn"].value_counts(normalize=True) * 100
print(churn_distribution)

plt.figure(figsize=(6, 4))
sns.countplot(data=df, x="Churn")
plt.title("Customer Churn Distribution")
plt.xlabel("Churn")
plt.ylabel("Number of Customers")
plt.tight_layout()
plt.savefig("dashboard/screenshots/01_churn_distribution.png", dpi=300, bbox_inches="tight")
plt.show()

print("""
Business insight:
The churn distribution shows the overall scale of customer loss. 
This helps estimate how serious churn is as a recurring revenue risk.
""")


# 12. Churn by contract type
contract_churn = df.groupby("Contract")["ChurnFlag"].mean().sort_values(ascending=False) * 100
print(contract_churn)
contract_churn.to_csv("data/processed/churn_by_contract.csv", header=["churn_rate_pct"])

plt.figure(figsize=(8, 4))
contract_churn.plot(kind="bar")
plt.title("Churn Rate by Contract Type")
plt.xlabel("Contract Type")
plt.ylabel("Churn Rate (%)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("dashboard/screenshots/02_churn_by_contract.png", dpi=300, bbox_inches="tight")
plt.show()

print("""
Business insight:
Month-to-month customers are expected to show the highest churn risk.
This suggests that contract conversion should be a key retention strategy.
""")


# 13. Churn by tenure group
tenure_churn = df.groupby("TenureGroup")["ChurnFlag"].mean().sort_values(ascending=False) * 100
print(tenure_churn)
tenure_churn.to_csv("data/processed/churn_by_tenure.csv", header=["churn_rate_pct"])

plt.figure(figsize=(8, 4))
tenure_churn.plot(kind="bar")
plt.title("Churn Rate by Tenure Group")
plt.xlabel("Tenure Group")
plt.ylabel("Churn Rate (%)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("dashboard/screenshots/03_churn_by_tenure.png", dpi=300, bbox_inches="tight")
plt.show()

print("""
Business insight:
Customers with shorter tenure are often more vulnerable to churn.
This supports the need for stronger onboarding and early-life customer engagement.
""")


# 14. Churn by payment method
payment_churn = df.groupby("PaymentMethod")["ChurnFlag"].mean().sort_values(ascending=False) * 100
print(payment_churn)
payment_churn.to_csv("data/processed/churn_by_payment_method.csv", header=["churn_rate_pct"])

plt.figure(figsize=(9, 4))
payment_churn.plot(kind="bar")
plt.title("Churn Rate by Payment Method")
plt.xlabel("Payment Method")
plt.ylabel("Churn Rate (%)")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.savefig("dashboard/screenshots/04_churn_by_payment_method.png", dpi=300, bbox_inches="tight")
plt.show()

print("""
Business insight:
Differences in churn by payment method may indicate billing friction or customer experience issues.
Payment journey improvements could reduce preventable churn.
""")


# 15. Churn by internet service
internet_churn = df.groupby("InternetService")["ChurnFlag"].mean().sort_values(ascending=False) * 100
print(internet_churn)
internet_churn.to_csv("data/processed/churn_by_internet_service.csv", header=["churn_rate_pct"])

plt.figure(figsize=(8, 4))
internet_churn.plot(kind="bar")
plt.title("Churn Rate by Internet Service")
plt.xlabel("Internet Service")
plt.ylabel("Churn Rate (%)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("dashboard/screenshots/05_churn_by_internet_service.png", dpi=300, bbox_inches="tight")
plt.show()

print("""
Business insight:
Churn by internet service helps identify whether specific service types are linked to dissatisfaction or higher switching behaviour.
""")


# 16. Monthly charges vs churn
plt.figure(figsize=(8, 4))
sns.boxplot(data=df, x="Churn", y="MonthlyCharges")
plt.title("Monthly Charges vs Churn")
plt.xlabel("Churn")
plt.ylabel("Monthly Charges")
plt.tight_layout()
plt.savefig("dashboard/screenshots/06_monthly_charges_vs_churn.png", dpi=300, bbox_inches="tight")
plt.show()

print("""
Business insight:
If churned customers have higher monthly charges, pricing or perceived value may be a churn driver.
High-value customers should be prioritised for retention.
""")


# 17. Customer segmentation summary
segment_summary = df.groupby("CustomerSegment").agg(
    customers=("customerID", "count"),
    churned_customers=("ChurnFlag", "sum"),
    churn_rate=("ChurnFlag", "mean"),
    monthly_revenue=("MonthlyCharges", "sum")
).reset_index()

segment_summary["churn_rate"] = segment_summary["churn_rate"] * 100
segment_summary = segment_summary.sort_values("churn_rate", ascending=False)

print(segment_summary)
segment_summary.to_csv("data/processed/customer_segment_summary.csv", index=False)

plt.figure(figsize=(9, 4))
sns.barplot(data=segment_summary, x="CustomerSegment", y="churn_rate")
plt.title("Churn Rate by Customer Segment")
plt.xlabel("Customer Segment")
plt.ylabel("Churn Rate (%)")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.savefig("dashboard/screenshots/07_customer_segment_churn.png", dpi=300, bbox_inches="tight")
plt.show()

print("""
Business insight:
Customer segmentation helps identify where retention efforts should be focused.
The most attractive retention target is usually a segment with both high churn risk and meaningful revenue contribution.
""")


# 18. Revenue at risk
revenue_at_risk = df[
    (df["Contract"] == "Month-to-month") &
    (df["tenure"] <= 12)
]["MonthlyCharges"].sum()

print("Monthly revenue at risk:", round(revenue_at_risk, 2))
kpi_summary = pd.DataFrame({
    "metric": [
        "Total Customers",
        "Churned Customers",
        "Churn Rate (%)",
        "Monthly Revenue",
        "Monthly Revenue Lost",
        "Monthly Revenue At Risk"
    ],
    "value": [
        total_customers,
        churned_customers,
        round(churn_rate, 2),
        round(monthly_revenue, 2),
        round(monthly_revenue_lost, 2),
        round(revenue_at_risk, 2)
    ]
})

kpi_summary.to_csv("data/processed/kpi_summary.csv", index=False)

print("""
Business insight:
Revenue at risk estimates the monthly revenue attached to customers most likely to churn.
This gives the business a financial basis for prioritising retention campaigns.
""")


# 19. Export summary tables
print("Analysis complete. Cleaned dataset, KPI tables, summary tables, and chart images saved to the data/processed and dashboard/screenshots folders.")