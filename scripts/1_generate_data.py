"""
LEVEL 1: GENERATING SAMPLE DATA
================================

This script creates a realistic supermarket sales dataset.
We generate data because you don't have an existing dataset yet.

What you'll learn:
- How to create data using pandas
- Understanding data structures (DataFrames)
- Saving data to CSV format
"""

# Step 1: Import necessary libraries
# ===================================
import pandas as pd
import numpy as np
from datetime import datetime, timedelta

# Set random seed for reproducibility (same results every time)
np.random.seed(42)

# Step 2: Define parameters for data generation
# ==============================================
NUM_TRANSACTIONS = 1000  # Number of sales records to create
NUM_BRANCHES = 3  # Number of store branches
BRANCHES = ['Branch A', 'Branch B', 'Branch C']

# Product categories in a supermarket
CATEGORIES = {
    'Grocery': {'min_price': 10, 'max_price': 50, 'min_qty': 1, 'max_qty': 10},
    'Electronics': {'min_price': 100, 'max_price': 1000, 'min_qty': 1, 'max_qty': 3},
    'Fashion': {'min_price': 20, 'max_price': 200, 'min_qty': 1, 'max_qty': 5},
    'Home & Garden': {'min_price': 30, 'max_price': 500, 'min_qty': 1, 'max_qty': 5},
    'Sports': {'min_price': 50, 'max_price': 300, 'min_qty': 1, 'max_qty': 3}
}

# Customer types
CUSTOMER_TYPES = ['Regular', 'Member']

# Payment methods
PAYMENT_METHODS = ['Cash', 'Credit Card', 'Debit Card', 'Mobile Payment']

# Step 3: Generate sample data
# =============================
print("Generating sample data...")

# Create empty lists to store data
data = {
    'Transaction_ID': [],
    'Date': [],
    'Branch': [],
    'Category': [],
    'Product': [],
    'Quantity': [],
    'Unit_Price': [],
    'Total_Amount': [],
    'Customer_Type': [],
    'Payment_Method': [],
    'Customer_Age': [],
    'Customer_Gender': []
}

# Generate transactions
start_date = datetime(2023, 1, 1)

for i in range(NUM_TRANSACTIONS):
    # Transaction ID
    data['Transaction_ID'].append(f'TXN{i+1:05d}')
    
    # Date (random date in 2023)
    random_days = np.random.randint(0, 365)
    transaction_date = start_date + timedelta(days=random_days)
    data['Date'].append(transaction_date)
    
    # Branch
    branch = np.random.choice(BRANCHES)
    data['Branch'].append(branch)
    
    # Category
    category = np.random.choice(list(CATEGORIES.keys()))
    data['Category'].append(category)
    
    # Product (simple product name based on category)
    products_by_category = {
        'Grocery': ['Rice', 'Wheat', 'Milk', 'Bread', 'Oil'],
        'Electronics': ['Laptop', 'Phone', 'Headphones', 'Charger'],
        'Fashion': ['Shirt', 'Jeans', 'Shoes', 'Dress'],
        'Home & Garden': ['Sofa', 'Bed', 'Chair', 'Table'],
        'Sports': ['Shoes', 'Ball', 'Racket', 'Gym Equipment']
    }
    product = np.random.choice(products_by_category[category])
    data['Product'].append(product)
    
    # Quantity
    cat_info = CATEGORIES[category]
    quantity = np.random.randint(cat_info['min_qty'], cat_info['max_qty'] + 1)
    data['Quantity'].append(quantity)
    
    # Unit Price
    unit_price = np.random.uniform(cat_info['min_price'], cat_info['max_price'])
    data['Unit_Price'].append(round(unit_price, 2))
    
    # Total Amount (Quantity × Unit Price)
    total_amount = quantity * unit_price
    data['Total_Amount'].append(round(total_amount, 2))
    
    # Customer Type
    customer_type = np.random.choice(CUSTOMER_TYPES)
    data['Customer_Type'].append(customer_type)
    
    # Payment Method
    payment_method = np.random.choice(PAYMENT_METHODS)
    data['Payment_Method'].append(payment_method)
    
    # Customer Age (18 to 80)
    age = np.random.randint(18, 81)
    data['Customer_Age'].append(age)
    
    # Customer Gender
    gender = np.random.choice(['Male', 'Female'])
    data['Customer_Gender'].append(gender)

# Step 4: Create a DataFrame
# ===========================
# A DataFrame is a 2D table (like Excel spreadsheet) with rows and columns
df = pd.DataFrame(data)

# Step 5: Display basic information
# ==================================
print(f"\n✓ Data generated successfully!")
print(f"Total records: {len(df)}")
print(f"\nFirst 5 rows of data:")
print(df.head())

print(f"\nData types:")
print(df.dtypes)

print(f"\nBasic statistics:")
print(df.describe())

# Step 6: Save to CSV file
# =========================
# Create data directory if it doesn't exist
import os
os.makedirs('data', exist_ok=True)

# Save the data
output_path = 'data/raw_data.csv'
df.to_csv(output_path, index=False)
print(f"\n✓ Data saved to '{output_path}'")

print("\n" + "="*50)
print("Next step: Run script 2_basic_analysis.py")
print("="*50)