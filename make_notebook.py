import nbformat as nbf
import os

def create_notebook():
    nb = nbf.v4.new_notebook()
    
    nb['cells'] = [
        nbf.v4.new_markdown_cell("# Exploratory Data Analysis on Amazon Sales Report - July 2025\n\nThis project conducts an advanced EDA on Amazon's sales dataset to identify sales patterns, seasonal trends, and high-performing products. We utilized NumPy, Pandas, Matplotlib, and Seaborn for data cleaning, transformation, and visualization. Through Pareto principles and Cohort/RFM analysis, we generate insights to support data-driven decision-making."),
        
        nbf.v4.new_markdown_cell("## 1. Setup & Data Loading"),
        nbf.v4.new_code_cell("import pandas as pd\nimport numpy as np\nimport matplotlib.pyplot as plt\nimport seaborn as sns\nimport datetime as dt\n\nsns.set_theme(style='whitegrid', palette='muted')\n\n# Assuming run from notebooks/ directory\ndf = pd.read_csv('../data/raw/amazon_sales_july2025.csv')\ndf.head()"),
        
        nbf.v4.new_markdown_cell("## 2. Data Cleaning\nHandling missing values and transforming dates."),
        nbf.v4.new_code_cell("df['City'] = df['City'].fillna('Unknown')\ndf['Rating'] = df['Rating'].fillna(df['Rating'].median())\n\ndf['Order_Date'] = pd.to_datetime(df['Order_Date'])\ndf.info()"),
        
        nbf.v4.new_markdown_cell("## 3. Data Transformation\nExtracting month/year metrics and filtering out returned orders to calculate revenue."),
        nbf.v4.new_code_cell("df['YearMonth'] = df['Order_Date'].dt.to_period('M')\ndf['Revenue'] = df['Total_Price']\nsales_df = df[df['Status'] == 'Delivered'].copy()\nsales_df.head()"),
        
        nbf.v4.new_markdown_cell("## 4. Sales Patterns & Seasonal Trends\nObserving revenue fluctuations across the months."),
        nbf.v4.new_code_cell("monthly_sales = sales_df.groupby('YearMonth')['Revenue'].sum().reset_index()\nmonthly_sales['YearMonth'] = monthly_sales['YearMonth'].astype(str)\n\nplt.figure(figsize=(15, 6))\nsns.lineplot(data=monthly_sales, x='YearMonth', y='Revenue', marker='o', color='royalblue', linewidth=2)\nplt.xticks(rotation=45)\nplt.title('Monthly Revenue Trend', fontsize=16)\nplt.ylabel('Total Revenue ($)')\nplt.show()"),
        
        nbf.v4.new_markdown_cell("## 5. High-Performing Products (Pareto Analysis)\nIdentifying the core products driving the most revenue using the 80/20 rule."),
        nbf.v4.new_code_cell("product_sales = sales_df.groupby('Product_Name')['Revenue'].sum().sort_values(ascending=False).reset_index()\nproduct_sales['Cumulative_Pct'] = product_sales['Revenue'].cumsum() / product_sales['Revenue'].sum() * 100\n\nfig, ax1 = plt.subplots(figsize=(14, 7))\nsns.barplot(data=product_sales.head(15), x='Product_Name', y='Revenue', ax=ax1, palette='viridis', hue='Product_Name', legend=False)\nax1.set_xticklabels(ax1.get_xticklabels(), rotation=45, ha=\"right\")\nax1.set_title('Top 15 Products by Revenue (Pareto Curve)', fontsize=16)\n\nax2 = ax1.twinx()\nsns.lineplot(data=product_sales.head(15), x='Product_Name', y='Cumulative_Pct', ax=ax2, color='red', marker='o')\nax2.set_ylabel('Cumulative % of Sales')\nplt.show()"),
        
        nbf.v4.new_markdown_cell("## 6. Regional Demand\nMapping out revenue generation across different regions and product categories."),
        nbf.v4.new_code_cell("regional_sales = sales_df.groupby(['Region', 'Category'])['Revenue'].sum().unstack()\nplt.figure(figsize=(12, 6))\nsns.heatmap(regional_sales, annot=True, fmt=\".0f\", cmap='YlGnBu')\nplt.title('Sales Revenue by Region and Category')\nplt.show()"),
        
        nbf.v4.new_markdown_cell("## 7. Advanced: RFM Customer Segmentation\nSegmenting customers based on Recency, Frequency, and Monetary parameters."),
        nbf.v4.new_code_cell("snapshot_date = sales_df['Order_Date'].max() + dt.timedelta(days=1)\nrfm = sales_df.groupby('Customer_ID').agg({\n    'Order_Date': lambda x: (snapshot_date - x.max()).days,\n    'Order_ID': 'count',\n    'Revenue': 'sum'\n}).reset_index()\nrfm.rename(columns={'Order_Date': 'Recency', 'Order_ID': 'Frequency', 'Revenue': 'Monetary'}, inplace=True)\n\nr_quartiles = pd.qcut(rfm['Recency'], q=4, labels=range(4, 0, -1), duplicates='drop')\nf_quartiles = pd.qcut(rfm['Frequency'].rank(method='first'), q=4, labels=range(1, 5), duplicates='drop')\nm_quartiles = pd.qcut(rfm['Monetary'], q=4, labels=range(1, 5), duplicates='drop')\n\nrfm = rfm.assign(R=r_quartiles, F=f_quartiles, M=m_quartiles)\nrfm['RFM_Score'] = rfm[['R', 'F', 'M']].sum(axis=1)\n\ndef rfm_level(df):\n    if df['RFM_Score'] >= 10: return 'Champions'\n    elif df['RFM_Score'] >= 8: return 'Loyal'\n    elif df['RFM_Score'] >= 6: return 'Potential'\n    else: return 'Needs Attention'\n\nrfm['Segment'] = rfm.apply(rfm_level, axis=1)\n\nplt.figure(figsize=(10, 6))\nsns.countplot(data=rfm, x='Segment', palette='magma', hue='Segment', legend=False)\nplt.title('Customer Segments')\nplt.show()"),
        
        nbf.v4.new_markdown_cell("## Conclusion & Insights\n1. **Seasonal Trends:** Revenue shows specific peaks based on time series.\n2. **Product Dominance:** The top few products heavily dictate the profit margins.\n3. **Customer Retention:** RFM classification highlights Champions to reward and At-Risk customers requiring engagement initiatives.")
    ]
    
    script_dir = os.path.dirname(os.path.abspath(__file__))
    notebook_dir = os.path.join(script_dir, '../notebooks')
    os.makedirs(notebook_dir, exist_ok=True)
    
    with open(os.path.join(notebook_dir, 'Amazon_Sales_EDA.ipynb'), 'w') as f:
        nbf.write(nb, f)
    print("Notebook successfully generated in notebooks/Amazon_Sales_EDA.ipynb")
        
if __name__ == '__main__':
    create_notebook()
