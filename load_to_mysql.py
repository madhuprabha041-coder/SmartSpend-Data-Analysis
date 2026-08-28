import pandas as pd
import mysql.connector

# Read the cleaned CSV
df = pd.read_csv("data/cleaned/transactions_cleaned.csv")

# Connect to MySQL
connection = mysql.connector.connect(
    host="localhost",
    port=3306,
    user="root",
    password="",
    database="data_analytics"
)

cursor = connection.cursor()

# Insert query
query = """
INSERT INTO smartspend_transactions
(transaction_id, date, category, amount, payment_mode, merchant, transaction_type)
VALUES (%s, %s, %s, %s, %s, %s, %s)
"""

# Insert each transaction
for _, row in df.iterrows():
    cursor.execute(
        query,
        (
            row["transaction_id"],
            row["date"],
            row["category"],
            row["amount"],
            row["payment_mode"],
            row["merchant"],
            row["transaction_type"]
        )
    )

connection.commit()

print(f"Successfully inserted {len(df)} records!")

cursor.close()
connection.close()