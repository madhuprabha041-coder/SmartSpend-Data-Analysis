import pandas as pd
import numpy as np

np.random.seed(42)

# Category and merchant relationships
category_merchants = {
    "Food": ["Swiggy", "Zomato", "Local Restaurant"],
    "Transport": ["Uber", "Ola", "APSRTC"],
    "Shopping": ["Amazon", "Flipkart", "Myntra"],
    "Entertainment": ["Netflix", "BookMyShow", "Spotify"],
    "Bills": ["Electricity Board", "Airtel", "Jio"],
    "Healthcare": ["Apollo", "MedPlus", "Local Pharmacy"],
    "Education": ["Udemy", "Coursera", "Book Store"]
}

payment_modes = ["UPI", "Card", "Cash", "Bank"]

data = []

# Generate 500 transactions
for i in range(500):

    # 10% income, 90% expense
    transaction_type = np.random.choice(
        ["Income", "Expense"],
        p=[0.10, 0.90]
    )

    if transaction_type == "Income":

        category = "Income"
        merchant = np.random.choice(
            ["Company Salary", "Freelance", "Scholarship"]
        )

        amount = np.random.randint(10000, 50000)

    else:

        category = np.random.choice(
            list(category_merchants.keys())
        )

        merchant = np.random.choice(
            category_merchants[category]
        )

        amount = np.random.randint(100, 5000)

    data.append({
        "transaction_id": f"T{i+1:04d}",
        "date": pd.Timestamp("2026-01-01") +
                pd.Timedelta(days=np.random.randint(0, 212)),
        "category": category,
        "amount": amount,
        "payment_mode": np.random.choice(payment_modes),
        "merchant": merchant,
        "transaction_type": transaction_type
    })

# Create DataFrame
df = pd.DataFrame(data)

# Save dataset
df.to_csv("data/raw/transactions.csv", index=False)

print("Dataset created successfully!")
print(f"Total transactions: {len(df)}")

print("\nTransaction type:")
print(df["transaction_type"].value_counts())

print("\nFirst 5 rows:")
print(df.head())