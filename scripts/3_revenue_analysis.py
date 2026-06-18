"""
LEVEL 3: REVENUE ANALYSIS
==========================

This script performs in-depth revenue analysis:
- Key Performance Indicators (KPIs)
- Revenue trends over time
- Customer segmentation
- Product performance
- Growth calculations
"""

# Step 1: Import libraries
# ========================
import pandas as pd
import numpy as np
from datetime import datetime

# Step 2: Load the data
# =====================
print("Loading processed data...")
df = pd.read_csv('data/processed_data.csv')
df['Date'] = pd.to_datetime(df['Date'])

print("✓ Data loaded successfully!\n")

# ==========================================
# SECTION A: KEY PERFORMANCE INDICATORS (KPIs)
# ==========================================
print("="*70)
print("SECTION A: KEY PERFORMANCE INDICATORS (KPIs)")
print("="*70)

# KPI 1: Total Revenue
total_revenue = df['Total_Amount'].sum()
print(f"\n1. TOTAL REVENUE: ${total_revenue:,.2f}")

# KPI 2: Total Transactions
total_transactions = len(df)
print(f"2. TOTAL TRANSACTIONS: {total_transactions:,}")

# KPI 3: Average Order Value (AOV)
aov = df['Total_Amount'].mean()
print(f"3. AVERAGE ORDER VALUE (AOV): ${aov:,.2f}")

# KPI 4: Total Quantity Sold
total_quantity = df['Quantity'].sum()
print(f"4. TOTAL QUANTITY SOLD: {total_quantity:,} units")

# KPI 5: Average Quantity per Transaction
avg_quantity = df['Quantity'].mean()
print(f"5. AVERAGE QUANTITY PER TRANSACTION: {avg_quantity:.2f} units")

# KPI 6: Customer Count (Unique transactions from unique customers)
# (In real data, you'd track unique customer IDs)
print(f"6. TOTAL NUMBER OF TRANSACTIONS: {total_transactions:,}")

# ==========================================
# SECTION B: REVENUE BY BRANCH (BRANCH PERFORMANCE)
# ==========================================
print("\n" + "="*70)
print("SECTION B: REVENUE BY BRANCH (BRANCH PERFORMANCE)")
print("="*70)

# Group by branch
branch_analysis = df.groupby('Branch').agg({
    'Total_Amount': ['sum', 'mean', 'count', 'min', 'max'],
    'Quantity': 'sum'
}).round(2)

branch_analysis.columns = ['Total_Revenue', 'Avg_Order_Value', 'Transaction_Count', 'Min_Order', 'Max_Order', 'Total_Qty']

print("\n" + branch_analysis.to_string())

# Calculate percentage contribution
print("\n\nBRANCH REVENUE CONTRIBUTION:")
branch_revenue = df.groupby('Branch')['Total_Amount'].sum()
for branch, revenue in branch_revenue.items():
    percentage = (revenue / total_revenue) * 100
    print(f"  {branch}: ${revenue:,.2f} ({percentage:.1f}%)")

# ==========================================
# SECTION C: REVENUE BY CATEGORY (PRODUCT PERFORMANCE)
# ==========================================
print("\n" + "="*70)
print("SECTION C: REVENUE BY CATEGORY (PRODUCT PERFORMANCE)")
print("="*70)

# Group by category
category_analysis = df.groupby('Category').agg({
    'Total_Amount': ['sum', 'mean', 'count', 'min', 'max'],
    'Quantity': 'sum'
}).round(2)

category_analysis.columns = ['Total_Revenue', 'Avg_Order_Value', 'Transaction_Count', 'Min_Order', 'Max_Order', 'Total_Qty']

print("\n" + category_analysis.to_string())

# Calculate percentage contribution
print("\n\nCATEGORY REVENUE CONTRIBUTION:")
category_revenue = df.groupby('Category')['Total_Amount'].sum().sort_values(ascending=False)
for category, revenue in category_revenue.items():
    percentage = (revenue / total_revenue) * 100
    print(f"  {category}: ${revenue:,.2f} ({percentage:.1f}%)")

# ==========================================
# SECTION D: REVENUE TRENDS OVER TIME
# ==========================================
print("\n" + "="*70)
print("SECTION D: REVENUE TRENDS OVER TIME")
print("="*70)

# Daily Revenue
print("\nDAILY REVENUE (Top 10 Days):")
daily_revenue = df.groupby('Date')['Total_Amount'].sum().sort_values(ascending=False).head(10)
for date, revenue in daily_revenue.items():
    print(f"  {date.strftime('%Y-%m-%d')}: ${revenue:,.2f}")

# Monthly Revenue
print("\nMONTHLY REVENUE:")
df['Month'] = df['Date'].dt.to_period('M')
monthly_revenue = df.groupby('Month')['Total_Amount'].sum()
for month, revenue in monthly_revenue.items():
    print(f"  {month}: ${revenue:,.2f}")

# Weekly Revenue Statistics
print("\nWEEKLY REVENUE STATISTICS:")
df['Week'] = df['Date'].dt.isocalendar().week
weekly_stats = df.groupby('Week')['Total_Amount'].agg(['sum', 'mean', 'count']).round(2)
weekly_stats.columns = ['Total_Revenue', 'Avg_Order', 'Transactions']
print(f"  Min weekly revenue: ${weekly_stats['Total_Revenue'].min():,.2f}")
print(f"  Max weekly revenue: ${weekly_stats['Total_Revenue'].max():,.2f}")
print(f"  Avg weekly revenue: ${weekly_stats['Total_Revenue'].mean():,.2f}")

# ==========================================
# SECTION E: CUSTOMER SEGMENTATION
# ==========================================
print("\n" + "="*70)
print("SECTION E: CUSTOMER SEGMENTATION")
print("="*70)

# Segment 1: By Customer Type
print("\n1. BY CUSTOMER TYPE:")
customer_type_analysis = df.groupby('Customer_Type').agg({
    'Total_Amount': ['sum', 'mean', 'count']
}).round(2)
customer_type_analysis.columns = ['Total_Revenue', 'Avg_Order', 'Transactions']
print(customer_type_analysis.to_string())

# Segment 2: By Payment Method
print("\n2. BY PAYMENT METHOD:")
payment_analysis = df.groupby('Payment_Method').agg({
    'Total_Amount': ['sum', 'mean', 'count']
}).round(2)
payment_analysis.columns = ['Total_Revenue', 'Avg_Order', 'Transactions']
print(payment_analysis.to_string())

# Segment 3: By Gender
print("\n3. BY GENDER:")
gender_analysis = df.groupby('Customer_Gender').agg({
    'Total_Amount': ['sum', 'mean', 'count']
}).round(2)
gender_analysis.columns = ['Total_Revenue', 'Avg_Order', 'Transactions']
print(gender_analysis.to_string())

# Segment 4: By Age Groups
print("\n4. BY AGE GROUPS:")
df['Age_Group'] = pd.cut(df['Customer_Age'], bins=[0, 25, 35, 45, 55, 65, 100],
                         labels=['18-25', '26-35', '36-45', '46-55', '56-65', '65+'])
age_analysis = df.groupby('Age_Group').agg({
    'Total_Amount': ['sum', 'mean', 'count']
}).round(2)
age_analysis.columns = ['Total_Revenue', 'Avg_Order', 'Transactions']
print(age_analysis.to_string())

# ==========================================
# SECTION F: TOP PERFORMERS
# ==========================================
print("\n" + "="*70)
print("SECTION F: TOP PERFORMERS")
print("="*70)

# Top products by revenue
print("\nTOP 10 PRODUCTS BY REVENUE:")
top_products = df.groupby('Product')['Total_Amount'].sum().nlargest(10)
for i, (product, revenue) in enumerate(top_products.items(), 1):
    print(f"  {i}. {product}: ${revenue:,.2f}")

# Top transactions
print("\nTOP 5 HIGHEST VALUE TRANSACTIONS:")
top_trans = df.nlargest(5, 'Total_Amount')[['Transaction_ID', 'Date', 'Category', 'Product', 'Total_Amount']]
for idx, row in top_trans.iterrows():
    print(f"  {row['Transaction_ID']}: {row['Category']} - {row['Product']} - ${row['Total_Amount']:,.2f}")

# ==========================================
# SECTION G: GROWTH ANALYSIS
# ==========================================
print("\n" + "="*70)
print("SECTION G: GROWTH ANALYSIS")
print("="*70)

# Calculate growth metrics
months = df['Month'].unique()
if len(months) > 1:
    print("\nMONTH-OVER-MONTH GROWTH:")
    monthly_rev = df.groupby('Month')['Total_Amount'].sum()
    for i in range(1, len(monthly_rev)):
        prev_month = monthly_rev.iloc[i-1]
        curr_month = monthly_rev.iloc[i]
        growth = ((curr_month - prev_month) / prev_month) * 100
        print(f"  {monthly_rev.index[i]}: {growth:+.1f}%")

# ==========================================
# SECTION H: SUMMARY REPORT
# ==========================================
print("\n" + "="*70)
print("EXECUTIVE SUMMARY")
print("="*70)

print(f"""
Total Revenue:               ${total_revenue:>15,.2f}
Total Transactions:          {total_transactions:>15,}
Average Order Value:         ${aov:>15,.2f}
Total Units Sold:            {total_quantity:>15,}

Top Branch:                  {branch_revenue.idxmax():>15} (${branch_revenue.max():,.2f})
Top Category:                {category_revenue.idxmax():>15} (${category_revenue.max():,.2f})

Analysis Period:             {df['Date'].min().strftime('%Y-%m-%d')} to {df['Date'].max().strftime('%Y-%m-%d')}
""")

print("="*70)
print("Next step: Run script 4_visualization.py")
print("="*70)