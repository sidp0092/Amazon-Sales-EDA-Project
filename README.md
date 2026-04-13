# Exploratory Data Analysis on Amazon Sales Report (July 2025)

## 📌 Project Overview
This project performs an advanced Exploratory Data Analysis (EDA) on an Amazon sales dataset to identify recurring sales patterns, seasonal trends, and high-performing product categories. Leveraging Python's data science ecosystem, the analysis extracts actionable business insights optimized for data-driven decision-making, covering product performance, regional demand, and revenue optimization.

## 🚀 Key Features and Analysis
- **Advanced Data Cleaning & Transformation**: Handled missing values dynamically, parsed complex date structures into cohort sequences, and calculated gross revenue from raw unit prices and discount metrics.
- **Time-Series Seasonality**: Tracked monthly baseline trends and revenue fluctuations.
- **Pareto Principle (80/20 Rule)**: Identified the top echelon of products contributing to the overwhelming majority of revenue.
- **Geographical Heatmapping**: Visualized the regional hotspots and demand across global markets.
- **RFM Customer Segmentation**: Segmented the customer base using Recency, Frequency, and Monetary (RFM) cohorts to classify them into 'Champions', 'Loyal', 'Potential', and 'Needs Attention'.

## 🛠️ Technology Stack
- **Python Data Libraries**: NumPy, Pandas
- **Visualization**: Matplotlib, Seaborn
- **Development Environment**: Jupyter Notebooks

## 📂 Project Structure
```text
├── data/
│   └── raw/amazon_sales_july2025.csv       # (Generated Dataset)
├── notebooks/
│   └── Amazon_Sales_EDA.ipynb              # Final presentation notebook
├── reports/
│   └── figures/                            # Exported High-Definition Visualizations
├── src/                                    # Raw Source Code
│   ├── generate_data.py                    # Synthetic Data Generator
│   ├── run_eda.py                          # Core Python Analytics Pipeline
│   └── make_notebook.py                    # Programmatic Python-to-Jupyter Converter
├── requirements.txt                        # Dependency Tree
└── README.md                               # Project documentation
```

## ⚙️ How to Run
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Generate the dataset (simulates a massive extraction from Amazon databases):
   ```bash
   python src/generate_data.py
   ```
3. Run the complete mathematical breakdown and visualizations:
   ```bash
   python src/run_eda.py
   ```
4. Explore the interactive notebook presentation:
   Open `notebooks/Amazon_Sales_EDA.ipynb` via Jupyter or VSCode.
