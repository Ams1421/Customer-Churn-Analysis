import pandas as pd

# Load dataset
df = pd.read_csv("dataset/customer_churn.csv")

print("\nORIGINAL SHAPE")
print(df.shape)

# Convert TotalCharges to numeric
df["TotalCharges"] = pd.to_numeric(
    df["TotalCharges"],
    errors="coerce"
)

print("\nNULL VALUES AFTER CONVERSION")
print(df["TotalCharges"].isnull().sum())

# Remove null rows
df.dropna(inplace=True)

# Remove duplicates
df.drop_duplicates(inplace=True)

print("\nFINAL SHAPE")
print(df.shape)

print("\nDATA TYPES")
print(df.dtypes)

# Save cleaned dataset
df.to_csv(
    "dataset/cleaned_customer_churn.csv",
    index=False
)

print("\nSUCCESS")
print("cleaned_customer_churn.csv created")