import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv(
    "dataset/cleaned_customer_churn.csv"
)

# Churn chart
plt.figure(figsize=(6,4))
sns.countplot(
    x="Churn",
    data=df
)
plt.title("Customer Churn")
plt.savefig("images/churn.png")
plt.close()

# Gender chart
plt.figure(figsize=(6,4))
sns.countplot(
    x="gender",
    data=df
)
plt.title("Gender Distribution")
plt.savefig("images/gender.png")
plt.close()

# Contract chart
plt.figure(figsize=(8,4))
sns.countplot(
    x="Contract",
    data=df
)
plt.title("Contract Types")
plt.xticks(rotation=45)
plt.savefig("images/contracts.png")
plt.close()

# Internet service
plt.figure(figsize=(8,4))
sns.countplot(
    x="InternetService",
    data=df
)
plt.title("Internet Services")
plt.savefig("images/internet.png")
plt.close()

# Payment methods
plt.figure(figsize=(10,5))
sns.countplot(
    y="PaymentMethod",
    data=df
)
plt.title("Payment Methods")
plt.savefig("images/payment.png")
plt.close()

print("\nSUCCESS")
print("Charts created successfully")