import pandas as pd

# Load cleaned data
df = pd.read_csv("dataset/cleaned_customer_churn.csv")

print("\n========================")
print("CUSTOMER CHURN ANALYSIS")
print("========================")

# Total customers
print("\nTOTAL CUSTOMERS")
print(len(df))

# Churn count
print("\nCHURN COUNT")
print(df["Churn"].value_counts())

# Churn percentage
print("\nCHURN PERCENTAGE")
print(df["Churn"].value_counts(normalize=True)*100)

# Gender
print("\nCUSTOMERS BY GENDER")
print(df["gender"].value_counts())

# Contract types
print("\nCONTRACT TYPES")
print(df["Contract"].value_counts())

# Internet service
print("\nINTERNET SERVICE")
print(df["InternetService"].value_counts())

# Payment methods
print("\nPAYMENT METHODS")
print(df["PaymentMethod"].value_counts())

# Average monthly charge
print("\nAVERAGE MONTHLY CHARGE")
print(df["MonthlyCharges"].mean())

# Average tenure
print("\nAVERAGE TENURE")
print(df["tenure"].mean())

# Total revenue
print("\nTOTAL REVENUE")
print(df["MonthlyCharges"].sum())

# Contract vs churn
print("\nCONTRACT VS CHURN")
print(
    pd.crosstab(
        df["Contract"],
        df["Churn"]
    )
)