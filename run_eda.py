import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os
import datetime as dt

# Configuration
INPUT_FILE = '../data/raw/amazon_sales_july2025.csv'
REPORTS_DIR = '../reports/figures'

# Set themes
sns.set_theme(style="whitegrid", palette="muted")

def main():
    script_dir = os.path.dirname(os.path.abspath(__file__))
    input_path = os.path.join(script_dir, INPUT_FILE)
    reports_dir = os.path.join(script_dir, REPORTS_DIR)
    os.makedirs(reports_dir, exist_ok=True)
    
    # 1. Load Data
    print("Loading data...")
    df = pd.read_csv(input_path)
    
    # 2. Data Cleaning
    print("Cleaning data...")
    # Fill missing strings
    df['City'] = df['City'].fillna('Unknown')
    # Fill missing rating with median (or drop)
    df['Rating'] = df['Rating'].fillna(df['Rating'].median())
    
    # Convert dates
    df['Order_Date'] = pd.to_datetime(df['Order_Date'])
    
    # 3. Data Transformation
    print("Transforming data...")
    df['YearMonth'] = df['Order_Date'].dt.to_period('M')
    df['Month'] = df['Order_Date'].dt.month
    df['Year'] = df['Order_Date'].dt.year
    df['Revenue'] = df['Total_Price']
    
    # Filter out returns for revenue calculation
    sales_df = df[df['Status'] == 'Delivered'].copy()
    
    # 4. Exploratory Data Analysis & Visualizations
    
    # A. Sales Patterns and Seasonal Trends
    print("Generating Time Series Analysis...")
    monthly_sales = sales_df.groupby('YearMonth')['Revenue'].sum().reset_index()
    monthly_sales['YearMonth'] = monthly_sales['YearMonth'].astype(str)
    
    plt.figure(figsize=(15, 6))
    sns.lineplot(data=monthly_sales, x='YearMonth', y='Revenue', marker='o', color='royalblue', linewidth=2)
    plt.xticks(rotation=45)
    plt.title('Monthly Revenue Trend (Jan 2023 - Jul 2025)', fontsize=16, fontweight='bold')
    plt.xlabel('Month-Year', fontsize=12)
    plt.ylabel('Total Revenue ($)', fontsize=12)
    plt.tight_layout()
    plt.savefig(os.path.join(reports_dir, '01_monthly_revenue_trend.png'), dpi=300)
    plt.close()
    
    # B. High-Performing Products (Pareto Analysis)
    print("Generating Product Performance Analysis...")
    product_sales = sales_df.groupby('Product_Name')['Revenue'].sum().sort_values(ascending=False).reset_index()
    product_sales['Cumulative_Pct'] = product_sales['Revenue'].cumsum() / product_sales['Revenue'].sum() * 100
    
    fig, ax1 = plt.subplots(figsize=(14, 7))
    sns.barplot(data=product_sales.head(15), x='Product_Name', y='Revenue', ax=ax1, palette='viridis')
    ax1.set_xticklabels(ax1.get_xticklabels(), rotation=45, ha="right")
    ax1.set_title('Top 15 Products by Revenue (Pareto Analysis)', fontsize=16, fontweight='bold')
    ax1.set_ylabel('Total Revenue ($)', fontsize=12)
    
    ax2 = ax1.twinx()
    sns.lineplot(data=product_sales.head(15), x='Product_Name', y='Cumulative_Pct', ax=ax2, color='red', marker='o', linewidth=2)
    ax2.set_ylabel('Cumulative % of Total Sales', fontsize=12)
    ax2.set_ylim(0, 110)
    plt.tight_layout()
    plt.savefig(os.path.join(reports_dir, '02_top_products_pareto.png'), dpi=300)
    plt.close()
    
    # C. Regional Demand
    print("Generating Regional Demand Analysis...")
    regional_sales = sales_df.groupby(['Region', 'Category'])['Revenue'].sum().unstack()
    
    plt.figure(figsize=(12, 7))
    sns.heatmap(regional_sales, annot=True, fmt=".0f", cmap='YlGnBu', linewidths=.5)
    plt.title('Sales Revenue Heatmap by Region and Category', fontsize=16, fontweight='bold')
    plt.ylabel('Region', fontsize=12)
    plt.xlabel('Product Category', fontsize=12)
    plt.tight_layout()
    plt.savefig(os.path.join(reports_dir, '03_regional_demand_heatmap.png'), dpi=300)
    plt.close()
    
    # D. Revenue Optimization (Discount Impact)
    print("Generating Discount Impact Analysis...")
    plt.figure(figsize=(10, 6))
    sns.scatterplot(data=sales_df, x='Discount_Pct', y='Quantity', alpha=0.5, color='coral')
    sns.regplot(data=sales_df, x='Discount_Pct', y='Quantity', scatter=False, color='darkred')
    plt.title('Impact of Discount on Quantity Sold', fontsize=16, fontweight='bold')
    plt.xlabel('Discount Percentage', fontsize=12)
    plt.ylabel('Quantity Sold', fontsize=12)
    plt.tight_layout()
    plt.savefig(os.path.join(reports_dir, '04_discount_impact.png'), dpi=300)
    plt.close()
    
    # E. Advanced: RFM Analysis
    print("Generating RFM Analysis...")
    snapshot_date = sales_df['Order_Date'].max() + dt.timedelta(days=1)
    rfm = sales_df.groupby('Customer_ID').agg({
        'Order_Date': lambda x: (snapshot_date - x.max()).days, # Recency
        'Order_ID': 'count', # Frequency
        'Revenue': 'sum' # Monetary
    }).reset_index()
    rfm.rename(columns={'Order_Date': 'Recency', 'Order_ID': 'Frequency', 'Revenue': 'MonetaryValue'}, inplace=True)
    
    # Segment customers simply based on quartiles for plotting
    r_labels = range(4, 0, -1)
    f_labels = range(1, 5)
    m_labels = range(1, 5)
    
    r_quartiles = pd.qcut(rfm['Recency'], q=4, labels=r_labels, duplicates='drop')
    f_quartiles = pd.qcut(rfm['Frequency'].rank(method='first'), q=4, labels=f_labels, duplicates='drop')
    m_quartiles = pd.qcut(rfm['MonetaryValue'], q=4, labels=m_labels, duplicates='drop')
    
    rfm = rfm.assign(R=r_quartiles, F=f_quartiles, M=m_quartiles)
    rfm['RFM_Score'] = rfm[['R', 'F', 'M']].sum(axis=1)
    
    def rfm_level(df):
        if df['RFM_Score'] >= 10: return 'Champions'
        elif df['RFM_Score'] >= 8: return 'Loyal'
        elif df['RFM_Score'] >= 6: return 'Potential'
        else: return 'Needs Attention'
        
    rfm['Segment'] = rfm.apply(rfm_level, axis=1)
    
    plt.figure(figsize=(10, 6))
    segment_counts = rfm['Segment'].value_counts()
    sns.barplot(x=segment_counts.index, y=segment_counts.values, palette='magma')
    plt.title('Customer Segments based on RFM Analysis', fontsize=16, fontweight='bold')
    plt.xlabel('Customer Segment', fontsize=12)
    plt.ylabel('Number of Customers', fontsize=12)
    plt.tight_layout()
    plt.savefig(os.path.join(reports_dir, '05_customer_segments_rfm.png'), dpi=300)
    plt.close()

    print("EDA Complete! Check reports/figures directory for visualizations.")
    
if __name__ == '__main__':
    main()
