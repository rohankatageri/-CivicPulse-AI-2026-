import pandas as pd

# Load dataset
df = pd.read_csv("civicpulse_complaints.csv")

print("========== CIVICPULSE AI DATA ANALYSIS ==========")

# 1. Dataset overview
print("\n1. DATASET INFORMATION")
print("Total Records:", len(df))
print("Total Columns:", len(df.columns))

print("\nColumn Names:")
print(df.columns.tolist())

# 2. Missing values
print("\n2. MISSING VALUES")
print(df.isnull().sum())

# 3. Duplicate records
print("\n3. DUPLICATE RECORDS")
print("Duplicates:", df.duplicated().sum())

# 4. Category analysis
print("\n4. COMPLAINTS BY CATEGORY")
print(df["CATEGORY"].value_counts())

# 5. Status analysis
print("\n5. COMPLAINT STATUS")
print(df["STATUS"].value_counts())

# 6. Location analysis
print("\n6. COMPLAINTS BY LOCATION")
print(df["LOCATION"].value_counts())

# 7. Convert date column
df["CREATED_AT"] = pd.to_datetime(
    df["CREATED_AT"],
    errors="coerce"
)

# 8. Daily complaint analysis
print("\n7. DAILY COMPLAINTS")
print(
    df.groupby(df["CREATED_AT"].dt.date)
    .size()
)

# 9. Save cleaned dataset
df.to_csv("civicpulse_cleaned_data.csv", index=False)

print("\nAnalysis completed successfully!")
print("Cleaned dataset saved.")