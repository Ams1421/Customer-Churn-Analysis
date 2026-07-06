import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report

# ==========================
# LOAD DATA
# ==========================
df = pd.read_csv("dataset/cleaned_customer_churn.csv")

print("\nDATASET SHAPE")
print(df.shape)

# ==========================
# ENCODE CATEGORICAL COLUMNS
# ==========================
le = LabelEncoder()

for col in df.columns:
    if df[col].dtype == "str":
        print("Encoding:", col)
        df[col] = le.fit_transform(df[col].astype(str))

# ==========================
# REMOVE CUSTOMER ID
# ==========================
X = df.drop(columns=["customerID", "Churn"])
y = df["Churn"]

# ==========================
# CHECK DATA TYPES
# ==========================
print("\nDATA TYPES AFTER ENCODING")
print(X.dtypes)

# ==========================
# TRAIN TEST SPLIT
# ==========================
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# ==========================
# MODEL
# ==========================
model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

print("\nTRAINING MODEL...")
model.fit(X_train, y_train)

# ==========================
# PREDICTION
# ==========================
pred = model.predict(X_test)

# ==========================
# RESULTS
# ==========================
accuracy = accuracy_score(y_test, pred)

print("\n========================")
print("MODEL RESULTS")
print("========================")
print("Accuracy:", round(accuracy * 100, 2), "%")

print("\nClassification Report")
print(classification_report(y_test, pred))