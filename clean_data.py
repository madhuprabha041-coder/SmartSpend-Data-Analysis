import pandas as pd

# Load the raw dataset
df = pd.read_csv("data/raw/transactions.csv")

# Display basic information
print("Original dataset:")
print(df.head())

print("\nMissing values:")
print(df.isnull().sum())

print("\nDuplicate rows:")
print(df.duplicated().sum())

# Convert date column to datetime
df["date"] = pd.to_datetime(df["date"])

# Remove duplicate rows
df = df.drop_duplicates()

# Sort data by date
df = df.sort_values("date")

# Save cleaned dataset
df.to_csv("data/cleaned/transactions_cleaned.csv", index=False)

print("\nCleaning completed!")
print(f"Total rows after cleaning: {len(df)}")