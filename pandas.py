import sqlite3
import pandas as pd

conn = sqlite3.connect('xyz.db')

df_customers = pd.read_sql_query("SELECT * FROM customers", conn)
df_sales = pd.read_sql_query("SELECT * FROM sales", conn)
df_orders = pd.read_sql_query("SELECT * FROM orders", conn)
df_items = pd.read_sql_query("SELECT * FROM items", conn)

# Merge tables
df = df_orders.merge(df_sales, on='sales_id') \
              .merge(df_customers, on='customer_id') \
              .merge(df_items, on='item_id')

# Filter age and non-null quantities
df = df[(df['age'] >= 18) & (df['age'] <= 35)]
df = df[df['quantity'].notnull()]

# Group and sum purchases
result = (
    df.groupby(['customer_id', 'age', 'item_name'], as_index=False)['quantity']
      .sum()
)
result = result[result['quantity'] > 0]

# Match output columns and order
result = result.rename(
    columns={'customer_id': 'Customer', 'age': 'Age', 'item_name': 'Item', 'quantity': 'Quantity'}
).sort_values(['Customer', 'Item'])

# Write to CSV with semicolon delimiter
result.to_csv('output_pandas.csv', sep=';', index=False)

conn.close()
