# clean_sales.py
import pandas as pd

# Load raw data
df = pd.read_csv('sales_raw.csv')

# Data cleaning & feature engineering
df['order_date'] = pd.to_datetime(df['order_date'])
df['month'] = df['order_date'].dt.month_name()
df['year'] = df['order_date'].dt.year
df['total_revenue'] = df['subtotal']

# Save cleaned dataset
df.to_csv('sales_cleaned.csv', index=False)
print("✅ Cleaned dataset saved as 'sales_cleaned.csv'")