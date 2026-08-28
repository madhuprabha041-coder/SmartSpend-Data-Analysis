import pandas as pd

# Load cleaned dataset
df = pd.read_csv("data/cleaned/transactions_cleaned.csv")

# Convert date
df["date"] = pd.to_datetime(df["date"])

# Separate income and expenses
income = df[df["transaction_type"] == "Income"]
expenses = df[df["transaction_type"] == "Expense"]

# Calculate totals
total_income = income["amount"].sum()
total_expenses = expenses["amount"].sum()
savings = total_income - total_expenses

# Calculate savings percentage
savings_percentage = (savings / total_income) * 100

print("===== SMARTSPEND FINANCIAL SUMMARY =====")

print(f"Total Income: ₹{total_income:,.2f}")
print(f"Total Expenses: ₹{total_expenses:,.2f}")
print(f"Savings: ₹{savings:,.2f}")
print(f"Savings Percentage: {savings_percentage:.2f}%")

print("\n===== TRANSACTION SUMMARY =====")

print(f"Total Transactions: {len(df)}")
print(f"Income Transactions: {len(income)}")
print(f"Expense Transactions: {len(expenses)}")
# Create month column
df["month"] = df["date"].dt.to_period("M")

# Monthly income
monthly_income = (
    df[df["transaction_type"] == "Income"]
    .groupby("month")["amount"]
    .sum()
)

# Monthly expenses
monthly_expenses = (
    df[df["transaction_type"] == "Expense"]
    .groupby("month")["amount"]
    .sum()
)

# Combine income and expenses
monthly_summary = pd.DataFrame({
    "Income": monthly_income,
    "Expenses": monthly_expenses
}).fillna(0)

# Calculate monthly savings
monthly_summary["Savings"] = (
    monthly_summary["Income"] -
    monthly_summary["Expenses"]
)

print("\n===== MONTHLY FINANCIAL SUMMARY =====")
print(monthly_summary)
# Payment mode analysis
payment_analysis = (
    expenses.groupby("payment_mode")["amount"]
    .agg(["count", "sum", "mean"])
    .sort_values("sum", ascending=False)
)

print("\n===== PAYMENT MODE ANALYSIS =====")
print(payment_analysis)
# Category-wise expense analysis
category_analysis = (
    expenses.groupby("category")["amount"]
    .agg(["count", "sum", "mean"])
    .sort_values("sum", ascending=False)
)

print("\n===== CATEGORY ANALYSIS =====")
print(category_analysis)
# Merchant-wise expense analysis
merchant_analysis = (
    expenses.groupby("merchant")["amount"]
    .agg(["count", "sum", "mean"])
    .sort_values("sum", ascending=False)
)

print("\n===== MERCHANT ANALYSIS =====")
print(merchant_analysis)
# Merchant-wise expense analysis
merchant_analysis = (
    expenses.groupby("merchant")["amount"]
    .agg(["count", "sum", "mean"])
    .sort_values("sum", ascending=False)
)

print("\n===== MERCHANT ANALYSIS =====")
print(merchant_analysis)