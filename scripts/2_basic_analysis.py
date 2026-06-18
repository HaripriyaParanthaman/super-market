"""
LEVEL 2: BASIC DATA ANALYSIS
============================

This script teaches you basic operations on data:
- Loading data from CSV
- Exploring data structure
- Filtering and sorting
- Basic calculations
"""

# Step 1: Import libraries
# ========================
import pandas as pd
import numpy as np

# Step 2: Load the data
# =====================
print("Loading data from CSV file...")
df = pd.read_csv('data/raw_data.csv')

# Convert Date column to datetime format
df['Date'] = pd.to_datetime(df['Date'])

print("✓ Data loaded successfully!")
print(f"Dataset shape: {df.shape[0]} rows, {df.shape[1]} columns\n")

# ==========================================
# SECTION A: UNDERSTANDING YOUR DATA
# ==========================================
print("="*60)
print("SECTION A: UNDERSTANDING YOUR DATA")
print("="*60)

# 1. Display first few rows
print("\n1. FIRST 5 ROWS:")
print(df.head())

# 2. Display column names
print("\n2. COLUMN NAMES:")
print(df.columns.tolist())

# 3. Display data types
print("\n3. DATA TYPES:")
print(df.dtypes)

# 4. Check for missing values
print("\n4. MISSING VALUES:")
print(df.isnull().sum())

# 5. Get basic statistics
print("\n5. BASIC STATISTICS:")
print(df.describe())

# ==========================================
# SECTION B: FILTERING DATA
# ==========================================
print("\n" + "="*60)
print("SECTION B: FILTERING DATA")
print("="*60)

# Filter 1: Get only Branch A sales
print("\n1. SALES FROM BRANCH A:")
branch_a_sales = df[df['Branch'] == 'Branch A']
print(f"Number of transactions: {len(branch_a_sales)}")
print(branch_a_sales.head(3))

# Filter 2: Get high-value transactions (Total_Amount > 500)
print("\n2. HIGH-VALUE TRANSACTIONS (Amount > $500):")
high_value = df[df['Total_Amount'] > 500]
print(f"Number of high-value transactions: {len(high_value)}")
print(high_value.head(3))

# Filter 3: Get sales from a specific category
print("\n3. GROCERY CATEGORY SALES:")
grocery = df[df['Category'] == 'Grocery']
print(f"Number of grocery transactions: {len(grocery)}")
print(f"Average grocery transaction value: ${grocery['Total_Amount'].mean():.2f}")

# Filter 4: Combine multiple conditions (AND)
print("\n4. ELECTRONICS SALES > $500:")
expensive_electronics = df[(df['Category'] == 'Electronics') & (df['Total_Amount'] > 500)]
print(f"Number of expensive electronics: {len(expensive_electronics)}")

# ==========================================
# SECTION C: SORTING DATA
# ==========================================
print("\n" + "="*60)
print("SECTION C: SORTING DATA")
print("="*60)

# Sort 1: Highest value transactions
print("\n1. TOP 5 HIGHEST VALUE TRANSACTIONS:")
top_transactions = df.nlargest(5, 'Total_Amount')[['Transaction_ID', 'Category', 'Quantity', 'Total_Amount']]
print(top_transactions)

# Sort 2: Lowest value transactions
print("\n2. TOP 5 LOWEST VALUE TRANSACTIONS:")
low_transactions = df.nsmallest(5, 'Total_Amount')[['Transaction_ID', 'Category', 'Quantity', 'Total_Amount']]
print(low_transactions)

# Sort 3: Sort by date
print("\n3. TRANSACTIONS SORTED BY DATE (First 5):")
sorted_by_date = df.sort_values('Date')[['Date', 'Category', 'Total_Amount']].head()
print(sorted_by_date)

# ==========================================
# SECTION D: BASIC CALCULATIONS
# ==========================================
print("\n" + "="*60)
print("SECTION D: BASIC CALCULATIONS")
print("="*60)

# Calculation 1: Total Revenue
print("\n1. TOTAL REVENUE:")
total_revenue = df['Total_Amount'].sum()
print(f"Total revenue: ${total_revenue:,.2f}")

# Calculation 2: Average transaction value
print("\n2. AVERAGE TRANSACTION VALUE:")
avg_transaction = df['Total_Amount'].mean()
print(f"Average transaction: ${avg_transaction:,.2f}")

# Calculation 3: Median (middle value)
print("\n3. MEDIAN TRANSACTION VALUE:")
median_transaction = df['Total_Amount'].median()
print(f"Median transaction: ${median_transaction:,.2f}")

# Calculation 4: Min and Max
print("\n4. MIN AND MAX TRANSACTION VALUES:")
min_transaction = df['Total_Amount'].min()
max_transaction = df['Total_Amount'].max()
print(f"Minimum: ${min_transaction:,.2f}")
print(f"Maximum: ${max_transaction:,.2f}")

# Calculation 5: Count transactions
print("\n5. COUNT OF TRANSACTIONS:")
total_transactions = len(df)
print(f"Total transactions: {total_transactions}")

# ==========================================
# SECTION E: GROUPING DATA
# ==========================================
print("\n" + "="*60)
print("SECTION E: GROUPING DATA")
print("="*60)

# Group 1: Revenue by Branch
print("\n1. REVENUE BY BRANCH:")
revenue_by_branch = df.groupby('Branch')['Total_Amount'].sum().sort_values(ascending=False)
for branch, revenue in revenue_by_branch.items():
    print(f"  {branch}: ${revenue:,.2f}")

# Group 2: Revenue by Category
print("\n2. REVENUE BY CATEGORY:")
revenue_by_category = df.groupby('Category')['Total_Amount'].sum().sort_values(ascending=False)
for category, revenue in revenue_by_category.items():
    print(f"  {category}: ${revenue:,.2f}")

# Group 3: Transaction count by Payment Method
print("\n3. TRANSACTION COUNT BY PAYMENT METHOD:")
payment_counts = df.groupby('Payment_Method').size()
for method, count in payment_counts.items():
    print(f"  {method}: {count} transactions")

# Group 4: Average transaction by Customer Type
print("\n4. AVERAGE TRANSACTION BY CUSTOMER TYPE:")
avg_by_customer = df.groupby('Customer_Type')['Total_Amount'].mean()
for ctype, avg in avg_by_customer.items():
    print(f"  {ctype}: ${avg:,.2f}")

# ==========================================
# SECTION F: SAVE PROCESSED DATA
# ==========================================
print("\n" + "="*60)
print("SAVING PROCESSED DATA")
print("="*60)

# Save cleaned data
df.to_csv('data/processed_data.csv', index=False)
print("\n✓ Processed data saved to 'data/processed_data.csv'")

print("\n" + "="*60)
print("Next step: Run script 3_revenue_analysis.py")
print("="*60)