import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta
import os
import uuid

# Configuration
NUM_ROWS = 15000
OUTPUT_DIR = '../data/raw'
OUTPUT_FILE = 'amazon_sales_july2025.csv'

# Set random seed for reproducibility
np.random.seed(42)
random.seed(42)

# Helpers
def random_date(start, end):
    return start + timedelta(
        seconds=random.randint(0, int((end - start).total_seconds()))
    )

# Categories and Products
categories = {
    'Electronics': [
        ('Smartphone X', 699, 1200), ('Laptop Pro', 1200, 2500), 
        ('Wireless Earbuds', 50, 150), ('Smart TV', 400, 1500), 
        ('Gaming Console', 300, 500)
    ],
    'Clothing': [
        ('Graphic T-Shirt', 15, 30), ('Denim Jeans', 40, 80), 
        ('Winter Jacket', 80, 200), ('Sneakers', 60, 150), 
        ('Athletic Shorts', 20, 45)
    ],
    'Home & Kitchen': [
        ('Coffee Maker', 40, 150), ('Blender', 30, 100), 
        ('Vacuum Cleaner', 100, 400), ('Bed Sheets', 25, 80), 
        ('Cookware Set', 50, 250)
    ],
    'Books': [
        ('Sci-Fi Novel', 10, 25), ('Biography', 15, 35), 
        ('Cookbook', 15, 40), ('Self-Help Book', 12, 30), 
        ("Children's Book", 8, 20)
    ],
    'Beauty': [
        ('Face Cream', 20, 60), ('Shampoo', 10, 30), 
        ('Perfume', 40, 120), ('Makeup Kit', 30, 80), 
        ('Sunscreen', 15, 40)
    ]
}

# Geographies
regions = {
    'North America': ['New York', 'Los Angeles', 'Chicago', 'Houston', 'Toronto', 'Vancouver'],
    'Europe': ['London', 'Berlin', 'Paris', 'Madrid', 'Rome', 'Amsterdam'],
    'Asia': ['Tokyo', 'Singapore', 'Mumbai', 'Seoul', 'Bangkok', 'Dubai'],
}

def generate_data():
    print(f"Generating {NUM_ROWS} rows of data...")
    
    start_date = datetime(2023, 1, 1)
    end_date = datetime(2025, 7, 31)
    
    data = []
    
    # Generate 5000 unique customer IDs to ensure repeat customers (for RFM analysis)
    customer_ids = [str(uuid.uuid4())[:8] for _ in range(5000)]
    
    for i in range(NUM_ROWS):
        # Order Details
        order_id = f"AMZ-{random.randint(1000000, 9999999)}"
        order_date = random_date(start_date, end_date)
        customer_id = random.choice(customer_ids)
        
        # Product Details
        category = random.choice(list(categories.keys()))
        product = random.choice(categories[category])
        product_name = product[0]
        base_price = round(random.uniform(product[1], product[2]), 2)
        
        # Quantity
        # Pareto/Normal distribution for quantity - mostly 1-2, occasionally more
        quantity = int(np.random.choice([1, 2, 3, 4, 5], p=[0.6, 0.25, 0.1, 0.04, 0.01]))
        
        # Discount (0% to 30%)
        # More likely to discount older items or specific categories
        if random.random() > 0.6:
            discount_pct = round(random.uniform(0.05, 0.30), 2)
        else:
            discount_pct = 0.0
            
        unit_price = base_price
        total_price = round((unit_price * quantity) * (1 - discount_pct), 2)
        
        # Region info
        # Introduce a slight regional bias to make analysis interesting
        region = random.choices(list(regions.keys()), weights=[0.5, 0.3, 0.2])[0]
        city = random.choice(regions[region])
        
        # Return Status (about 5% returns)
        is_returned = 'Returned' if random.random() < 0.05 else 'Delivered'
        
        # Rating (1 to 5) - Slightly skewed towards 4s and 5s
        if is_returned == 'Returned':
            rating = random.choices([1, 2, 3, 4, 5], weights=[0.5, 0.3, 0.1, 0.05, 0.05])[0]
        else:
            rating = random.choices([1, 2, 3, 4, 5], weights=[0.05, 0.05, 0.2, 0.4, 0.3])[0]
            
        # Introduce some anomalies (Null values) to simulate real-world data
        # About 2% chance of missing rating, 1% missing city
        if random.random() < 0.02: rating = np.nan
        if random.random() < 0.01: city = np.nan
        
        data.append({
            'Order_ID': order_id,
            'Order_Date': order_date.strftime('%Y-%m-%d %H:%M:%S'),
            'Customer_ID': customer_id,
            'Category': category,
            'Product_Name': product_name,
            'Unit_Price': unit_price,
            'Quantity': quantity,
            'Discount_Pct': discount_pct,
            'Total_Price': total_price,
            'Region': region,
            'City': city,
            'Status': is_returned,
            'Rating': rating
        })
        
    df = pd.DataFrame(data)
    
    # Make sure output directory exists
    script_dir = os.path.dirname(os.path.abspath(__file__))
    out_dir_path = os.path.join(script_dir, OUTPUT_DIR)
    os.makedirs(out_dir_path, exist_ok=True)
    
    # Save to CSV
    out_file_path = os.path.join(out_dir_path, OUTPUT_FILE)
    df.to_csv(out_file_path, index=False)
    
    print(f"Data successfully generated and saved to {out_file_path}")
    print(df.head())
    print("\nDataset Info:")
    print(df.info())

if __name__ == '__main__':
    generate_data()
