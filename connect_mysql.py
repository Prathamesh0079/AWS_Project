import mysql.connector
import pandas as pd

# Database connection
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="realm@drid7",
    database="company"
)

# Query to join all relevant tables
query = """
SELECT 
    c.customer_name, 
    c.region, 
    p.product_name, 
    p.category, 
    o.order_date, 
    oi.quantity, 
    oi.subtotal
FROM order_items oi
JOIN orders o ON oi.order_id = o.order_id
JOIN customers c ON o.customer_id = c.customer_id
JOIN products p ON oi.product_id = p.product_id;
"""

# Fetch data
df = pd.read_sql(query, conn)
conn.close()

# Save to CSV
df.to_csv('sales_raw.csv', index=False)
print("✅ Raw sales data exported to 'sales_raw.csv'")