# SmartSpend – Personal Expense Analysis & Spending Insights

## 📌 Project Overview

SmartSpend is a data analytics project designed to analyze personal transaction data and identify spending patterns, monthly trends, category-wise expenses, and high-value transactions.

The project demonstrates an end-to-end data analytics workflow using Python, SQL/MySQL, and Power BI.

## 🎯 Objectives

* Analyze personal transaction data
* Clean and preprocess raw transaction data
* Identify monthly spending trends
* Analyze category-wise spending
* Identify top merchants
* Identify high-value transactions
* Store and analyze data using MySQL
* Build an interactive Power BI dashboard
* Generate actionable spending insights

## 🛠️ Technologies Used

* **Python**
* **Pandas**
* **NumPy**
* **SQL**
* **MySQL**
* **Power BI**
* **Git & GitHub**

## 📂 Project Structure

```text
SmartSpend-Data-Analysis/
│
├── dashboard/
│
├── data/
│   ├── raw/
│   │   └── transactions.csv
│   │
│   └── cleaned/
│       └── transactions_cleaned.csv
│
├── notebooks/
│
├── src/
│
├── analysis.py
├── clean_data.py
├── generate_data.py
├── load_to_mysql.py
├── SmartSpend.pbix
├── .gitignore
└── README.md
```

## 🔄 Project Workflow

```text
Raw Transaction Data
        ↓
Data Generation
        ↓
Data Cleaning & Preprocessing
        ↓
Exploratory Data Analysis
        ↓
MySQL Database
        ↓
SQL Analysis
        ↓
Power BI Dashboard
        ↓
Spending Insights
```

## 📊 Analysis Performed

### Monthly Spending Analysis

Analyzed total spending across different months to identify changes in spending patterns.

### Category-wise Spending

Analyzed spending across categories such as:

* Healthcare
* Bills
* Transport
* Entertainment
* Food
* Education
* Shopping

### Merchant Analysis

Identified merchants with the highest transaction spending.

### High-Value Transactions

Identified transactions with comparatively high spending values to understand major expense areas.

## 📈 Key Insights

The analysis provides insights into:

* Overall spending behavior
* Monthly spending trends
* Major spending categories
* Top merchants
* High-value transactions
* Areas where spending can potentially be reduced

## 📊 Power BI Dashboard

An interactive Power BI dashboard is included in the project to visualize:

* Total Spending
* Average Transaction
* Monthly Spending
* Category-wise Spending
* Top Merchants
* High-Value Transactions

## 🗄️ SQL Analysis

SQL/MySQL is used to store the cleaned transaction data and perform analytical queries for:

* Aggregations
* Category analysis
* Monthly analysis
* Merchant analysis
* High-value transaction analysis

## 🚀 How to Run the Project

### 1. Clone the repository

```bash
git clone https://github.com/madhuprabha041-coder/SmartSpend-Data-Analysis.git
```

### 2. Navigate to the project

```bash
cd SmartSpend-Data-Analysis
```

### 3. Install required Python libraries

```bash
pip install pandas numpy mysql-connector-python
```

### 4. Generate the transaction data

```bash
python generate_data.py
```

### 5. Clean the data

```bash
python clean_data.py
```

### 6. Run the analysis

```bash
python analysis.py
```

### 7. Load the data into MySQL

Configure your MySQL connection in `load_to_mysql.py` and run:

```bash
python load_to_mysql.py
```

## 💡 Business Value

SmartSpend demonstrates how data analytics can be used to transform raw transaction data into meaningful financial insights that can support better spending decisions.

## 👩‍💻 Author

**Madhu Prabha**

Aspiring Data Analyst | Python | SQL | Power BI
