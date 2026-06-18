"""
LEVEL 4: DATA VISUALIZATION
============================

This script creates professional visualizations:
- Bar charts for comparisons
- Line charts for trends
- Pie charts for distributions
- Histograms for distributions
"""

# Step 1: Import libraries
# ========================
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime

# Set style for better-looking plots
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (14, 10)

# Step 2: Load the data
# =====================
print("Loading data...")
df = pd.read_csv('data/processed_data.csv')
df['Date'] = pd.to_datetime(df['Date'])

print("✓ Data loaded successfully!\n")

# Create output directory for visualizations
import os
os.makedirs('visualizations', exist_ok=True)

# ==========================================
# VISUALIZATION 1: REVENUE BY BRANCH
# ==========================================
print("Creating visualization 1: Revenue by Branch...")
fig, ax = plt.subplots(figsize=(10, 6))

branch_revenue = df.groupby('Branch')['Total_Amount'].sum().sort_values(ascending=False)
colors = ['#2ecc71', '#3498db', '#e74c3c']  # Green, Blue, Red
bars = ax.bar(branch_revenue.index, branch_revenue.values, color=colors, edgecolor='black', linewidth=1.5)

# Add value labels on bars
for bar in bars:
    height = bar.get_height()
    ax.text(bar.get_x() + bar.get_width()/2., height,
            f'${height:,.0f}',
            ha='center', va='bottom', fontsize=11, fontweight='bold')

ax.set_title('Total Revenue by Branch', fontsize=16, fontweight='bold', pad=20)
ax.set_ylabel('Revenue ($)', fontsize=12, fontweight='bold')
ax.set_xlabel('Branch', fontsize=12, fontweight='bold')
ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'${x/1000:.0f}K'))

plt.tight_layout()
plt.savefig('visualizations/01_revenue_by_branch.png', dpi=300, bbox_inches='tight')
print("  ✓ Saved: visualizations/01_revenue_by_branch.png")

# ==========================================
# VISUALIZATION 2: REVENUE BY CATEGORY
# ==========================================
print("Creating visualization 2: Revenue by Category...")
fig, ax = plt.subplots(figsize=(10, 6))

category_revenue = df.groupby('Category')['Total_Amount'].sum().sort_values(ascending=False)
colors_cat = plt.cm.Set3(np.linspace(0, 1, len(category_revenue)))
bars = ax.bar(category_revenue.index, category_revenue.values, color=colors_cat, edgecolor='black', linewidth=1.5)

# Add value labels on bars
for bar in bars:
    height = bar.get_height()
    ax.text(bar.get_x() + bar.get_width()/2., height,
            f'${height:,.0f}',
            ha='center', va='bottom', fontsize=10, fontweight='bold')

ax.set_title('Total Revenue by Product Category', fontsize=16, fontweight='bold', pad=20)
ax.set_ylabel('Revenue ($)', fontsize=12, fontweight='bold')
ax.set_xlabel('Category', fontsize=12, fontweight='bold')
ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'${x/1000:.0f}K'))
plt.xticks(rotation=45, ha='right')

plt.tight_layout()
plt.savefig('visualizations/02_revenue_by_category.png', dpi=300, bbox_inches='tight')
print("  ✓ Saved: visualizations/02_revenue_by_category.png")

# ==========================================
# VISUALIZATION 3: REVENUE DISTRIBUTION (PIE CHART)
# ==========================================
print("Creating visualization 3: Revenue Distribution by Category...")
fig, ax = plt.subplots(figsize=(10, 8))

category_revenue = df.groupby('Category')['Total_Amount'].sum()
colors_pie = plt.cm.Pastel1(np.linspace(0, 1, len(category_revenue)))
explode = [0.05] * len(category_revenue)  # Slightly separate all slices

wedges, texts, autotexts = ax.pie(category_revenue.values,
                                    labels=category_revenue.index,
                                    autopct='%1.1f%%',
                                    colors=colors_pie,
                                    explode=explode,
                                    startangle=90,
                                    textprops={'fontsize': 11, 'fontweight': 'bold'})

# Enhance percentage text
for autotext in autotexts:
    autotext.set_color('white')
    autotext.set_fontsize(10)
    autotext.set_fontweight('bold')

ax.set_title('Revenue Distribution by Product Category', fontsize=16, fontweight='bold', pad=20)

plt.tight_layout()
plt.savefig('visualizations/03_revenue_distribution.png', dpi=300, bbox_inches='tight')
print("  ✓ Saved: visualizations/03_revenue_distribution.png")

# ==========================================
# VISUALIZATION 4: DAILY REVENUE TREND
# ==========================================
print("Creating visualization 4: Daily Revenue Trend...")
fig, ax = plt.subplots(figsize=(14, 6))

daily_revenue = df.groupby('Date')['Total_Amount'].sum().sort_index()

ax.plot(daily_revenue.index, daily_revenue.values, linewidth=2, color='#3498db', marker='o', markersize=4)
ax.fill_between(daily_revenue.index, daily_revenue.values, alpha=0.3, color='#3498db')

ax.set_title('Daily Revenue Trend', fontsize=16, fontweight='bold', pad=20)
ax.set_ylabel('Revenue ($)', fontsize=12, fontweight='bold')
ax.set_xlabel('Date', fontsize=12, fontweight='bold')
ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'${x/1000:.0f}K'))
ax.grid(True, alpha=0.3)

# Rotate x-axis labels
plt.xticks(rotation=45, ha='right')

plt.tight_layout()
plt.savefig('visualizations/04_daily_revenue_trend.png', dpi=300, bbox_inches='tight')
print("  ✓ Saved: visualizations/04_daily_revenue_trend.png")

# ==========================================
# VISUALIZATION 5: REVENUE COMPARISON (BRANCH vs CATEGORY)
# ==========================================
print("Creating visualization 5: Revenue by Branch and Category...")
fig, ax = plt.subplots(figsize=(12, 6))

# Create a pivot table for better visualization
pivot_data = df.pivot_table(values='Total_Amount', index='Category', columns='Branch', aggfunc='sum')

pivot_data.plot(kind='bar', ax=ax, color=['#2ecc71', '#3498db', '#e74c3c'], edgecolor='black', linewidth=1.5)

ax.set_title('Revenue Comparison: Branch × Category', fontsize=16, fontweight='bold', pad=20)
ax.set_ylabel('Revenue ($)', fontsize=12, fontweight='bold')
ax.set_xlabel('Category', fontsize=12, fontweight='bold')
ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'${x/1000:.0f}K'))
ax.legend(title='Branch', fontsize=10)
plt.xticks(rotation=45, ha='right')

plt.tight_layout()
plt.savefig('visualizations/05_branch_category_comparison.png', dpi=300, bbox_inches='tight')
print("  ✓ Saved: visualizations/05_branch_category_comparison.png")

# ==========================================
# VISUALIZATION 6: TRANSACTION VALUE DISTRIBUTION
# ==========================================
print("Creating visualization 6: Transaction Value Distribution...")
fig, ax = plt.subplots(figsize=(10, 6))

ax.hist(df['Total_Amount'], bins=30, color='#9b59b6', edgecolor='black', alpha=0.7)

ax.set_title('Distribution of Transaction Values', fontsize=16, fontweight='bold', pad=20)
ax.set_xlabel('Transaction Value ($)', fontsize=12, fontweight='bold')
ax.set_ylabel('Number of Transactions', fontsize=12, fontweight='bold')
ax.grid(True, alpha=0.3, axis='y')

# Add statistics text
mean_val = df['Total_Amount'].mean()
median_val = df['Total_Amount'].median()
ax.axvline(mean_val, color='red', linestyle='--', linewidth=2, label=f'Mean: ${mean_val:.0f}')
ax.axvline(median_val, color='green', linestyle='--', linewidth=2, label=f'Median: ${median_val:.0f}')
ax.legend()

plt.tight_layout()
plt.savefig('visualizations/06_transaction_distribution.png', dpi=300, bbox_inches='tight')
print("  ✓ Saved: visualizations/06_transaction_distribution.png")

# ==========================================
# VISUALIZATION 7: REVENUE BY PAYMENT METHOD
# ==========================================
print("Creating visualization 7: Revenue by Payment Method...")
fig, ax = plt.subplots(figsize=(10, 6))

payment_revenue = df.groupby('Payment_Method')['Total_Amount'].sum().sort_values(ascending=True)
colors_payment = plt.cm.Spectral(np.linspace(0, 1, len(payment_revenue)))
bars = ax.barh(payment_revenue.index, payment_revenue.values, color=colors_payment, edgecolor='black', linewidth=1.5)

# Add value labels
for i, bar in enumerate(bars):
    width = bar.get_width()
    ax.text(width, bar.get_y() + bar.get_height()/2.,
            f'${width:,.0f}',
            ha='left', va='center', fontsize=11, fontweight='bold', labelpad=5)

ax.set_title('Total Revenue by Payment Method', fontsize=16, fontweight='bold', pad=20)
ax.set_xlabel('Revenue ($)', fontsize=12, fontweight='bold')
ax.xaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'${x/1000:.0f}K'))

plt.tight_layout()
plt.savefig('visualizations/07_revenue_by_payment.png', dpi=300, bbox_inches='tight')
print("  ✓ Saved: visualizations/07_revenue_by_payment.png")

# ==========================================
# VISUALIZATION 8: CUSTOMER SEGMENTATION
# ==========================================
print("Creating visualization 8: Revenue by Customer Type and Gender...")
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))

# By Customer Type
customer_revenue = df.groupby('Customer_Type')['Total_Amount'].sum()
ax1.bar(customer_revenue.index, customer_revenue.values, color=['#e74c3c', '#2ecc71'], edgecolor='black', linewidth=1.5)
for i, v in enumerate(customer_revenue.values):
    ax1.text(i, v, f'${v:,.0f}', ha='center', va='bottom', fontweight='bold')
ax1.set_title('Revenue by Customer Type', fontsize=14, fontweight='bold')
ax1.set_ylabel('Revenue ($)', fontsize=11, fontweight='bold')
ax1.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'${x/1000:.0f}K'))

# By Gender
gender_revenue = df.groupby('Customer_Gender')['Total_Amount'].sum()
ax2.bar(gender_revenue.index, gender_revenue.values, color=['#3498db', '#f39c12'], edgecolor='black', linewidth=1.5)
for i, v in enumerate(gender_revenue.values):
    ax2.text(i, v, f'${v:,.0f}', ha='center', va='bottom', fontweight='bold')
ax2.set_title('Revenue by Gender', fontsize=14, fontweight='bold')
ax2.set_ylabel('Revenue ($)', fontsize=11, fontweight='bold')
ax2.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'${x/1000:.0f}K'))

plt.tight_layout()
plt.savefig('visualizations/08_customer_segmentation.png', dpi=300, bbox_inches='tight')
print("  ✓ Saved: visualizations/08_customer_segmentation.png")

# ==========================================
# VISUALIZATION 9: TOP 10 PRODUCTS
# ==========================================
print("Creating visualization 9: Top 10 Products by Revenue...")
fig, ax = plt.subplots(figsize=(12, 7))

top_products = df.groupby('Product')['Total_Amount'].sum().nlargest(10).sort_values(ascending=True)
colors_products = plt.cm.viridis(np.linspace(0, 1, len(top_products)))
bars = ax.barh(top_products.index, top_products.values, color=colors_products, edgecolor='black', linewidth=1.5)

# Add value labels
for i, bar in enumerate(bars):
    width = bar.get_width()
    ax.text(width, bar.get_y() + bar.get_height()/2.,
            f'${width:,.0f}',
            ha='left', va='center', fontsize=10, fontweight='bold', labelpad=5)

ax.set_title('Top 10 Products by Revenue', fontsize=16, fontweight='bold', pad=20)
ax.set_xlabel('Revenue ($)', fontsize=12, fontweight='bold')
ax.xaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'${x/1000:.0f}K'))

plt.tight_layout()
plt.savefig('visualizations/09_top_products.png', dpi=300, bbox_inches='tight')
print("  ✓ Saved: visualizations/09_top_products.png")

# ==========================================
# VISUALIZATION 10: SUMMARY DASHBOARD
# ==========================================
print("Creating visualization 10: Summary Dashboard...")
fig = plt.figure(figsize=(16, 10))
gs = fig.add_gridspec(3, 3, hspace=0.3, wspace=0.3)

# Calculate metrics
total_revenue = df['Total_Amount'].sum()
total_transactions = len(df)
avg_order = df['Total_Amount'].mean()
total_quantity = df['Quantity'].sum()

# 1. Total Revenue (text)
ax1 = fig.add_subplot(gs[0, 0])
ax1.text(0.5, 0.5, f'${total_revenue:,.0f}', ha='center', va='center', fontsize=28, fontweight='bold', color='#2ecc71')
ax1.text(0.5, 0.1, 'Total Revenue', ha='center', va='center', fontsize=14, fontweight='bold')
ax1.set_xlim(0, 1)
ax1.set_ylim(0, 1)
ax1.axis('off')
ax1.add_patch(plt.Rectangle((0.05, 0.05), 0.9, 0.9, fill=False, edgecolor='#2ecc71', linewidth=3))

# 2. Total Transactions (text)
ax2 = fig.add_subplot(gs[0, 1])
ax2.text(0.5, 0.5, f'{total_transactions:,}', ha='center', va='center', fontsize=28, fontweight='bold', color='#3498db')
ax2.text(0.5, 0.1, 'Transactions', ha='center', va='center', fontsize=14, fontweight='bold')
ax2.set_xlim(0, 1)
ax2.set_ylim(0, 1)
ax2.axis('off')
ax2.add_patch(plt.Rectangle((0.05, 0.05), 0.9, 0.9, fill=False, edgecolor='#3498db', linewidth=3))

# 3. Avg Order Value (text)
ax3 = fig.add_subplot(gs[0, 2])
ax3.text(0.5, 0.5, f'${avg_order:,.0f}', ha='center', va='center', fontsize=24, fontweight='bold', color='#e74c3c')
ax3.text(0.5, 0.1, 'Avg Order Value', ha='center', va='center', fontsize=14, fontweight='bold')
ax3.set_xlim(0, 1)
ax3.set_ylim(0, 1)
ax3.axis('off')
ax3.add_patch(plt.Rectangle((0.05, 0.05), 0.9, 0.9, fill=False, edgecolor='#e74c3c', linewidth=3))

# 4. Revenue by Branch
ax4 = fig.add_subplot(gs[1, :2])
branch_rev = df.groupby('Branch')['Total_Amount'].sum().sort_values(ascending=False)
ax4.bar(branch_rev.index, branch_rev.values, color=['#2ecc71', '#3498db', '#e74c3c'], edgecolor='black', linewidth=1.5)
ax4.set_title('Revenue by Branch', fontweight='bold', fontsize=12)
ax4.set_ylabel('Revenue ($)')
ax4.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'${x/1000:.0f}K'))

# 5. Transaction Count by Payment Method
ax5 = fig.add_subplot(gs[1, 2])
payment_count = df.groupby('Payment_Method').size()
ax5.barh(payment_count.index, payment_count.values, color='#9b59b6', edgecolor='black', linewidth=1.5)
ax5.set_title('Transactions by Payment', fontweight='bold', fontsize=12)
ax5.set_xlabel('Count')

# 6. Category Distribution
ax6 = fig.add_subplot(gs[2, 0])
category_rev = df.groupby('Category')['Total_Amount'].sum().sort_values(ascending=True)
ax6.barh(category_rev.index, category_rev.values, color=plt.cm.Set3(np.linspace(0, 1, len(category_rev))), edgecolor='black', linewidth=1.5)
ax6.set_title('Revenue by Category', fontweight='bold', fontsize=12)
ax6.set_xlabel('Revenue ($)')
ax6.xaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'${x/1000:.0f}K'))

# 7. Daily Trend
ax7 = fig.add_subplot(gs[2, 1:])
daily_rev = df.groupby('Date')['Total_Amount'].sum().sort_index()
ax7.plot(daily_rev.index, daily_rev.values, linewidth=2, color='#3498db', marker='o', markersize=3)
ax7.fill_between(daily_rev.index, daily_rev.values, alpha=0.3, color='#3498db')
ax7.set_title('Daily Revenue Trend', fontweight='bold', fontsize=12)
ax7.set_ylabel('Revenue ($)')
ax7.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'${x/1000:.0f}K'))
ax7.grid(True, alpha=0.3)
plt.setp(ax7.xaxis.get_majorticklabels(), rotation=45, ha='right')

fig.suptitle('Supermarket Sales Revenue Analysis Dashboard', fontsize=18, fontweight='bold', y=0.995)

plt.savefig('visualizations/10_summary_dashboard.png', dpi=300, bbox_inches='tight')
print("  ✓ Saved: visualizations/10_summary_dashboard.png")

# ==========================================
# COMPLETION MESSAGE
# ==========================================
print("\n" + "="*70)
print("✓ ALL VISUALIZATIONS CREATED SUCCESSFULLY!")
print("="*70)
print("\nVisualization files saved in 'visualizations/' directory:")
print("  1. revenue_by_branch.png")
print("  2. revenue_by_category.png")
print("  3. revenue_distribution.png")
print("  4. daily_revenue_trend.png")
print("  5. branch_category_comparison.png")
print("  6. transaction_distribution.png")
print("  7. revenue_by_payment.png")
print("  8. customer_segmentation.png")
print("  9. top_products.png")
print("  10. summary_dashboard.png")
print("\n" + "="*70)
print("PROJECT COMPLETE!")
print("="*70)