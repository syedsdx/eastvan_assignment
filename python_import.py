import sqlite3
import csv

conn = sqlite3.connect('xyz.db')
cur = conn.cursor()

query = """
SELECT
    c.customer_id AS Customer,
    c.age AS Age,
    i.item_name AS Item,
    SUM(o.quantity) AS Quantity
FROM customers c
JOIN sales s ON c.customer_id = s.customer_id
JOIN orders o ON s.sales_id = o.sales_id
JOIN items i ON o.item_id = i.item_id
WHERE c.age BETWEEN 18 AND 35
  AND o.quantity IS NOT NULL
GROUP BY c.customer_id, c.age, i.item_name
HAVING Quantity > 0
ORDER BY c.customer_id, i.item_name
"""

cur.execute(query)
rows = cur.fetchall()
headers = [desc[0] for desc in cur.description]

with open('output_sql.csv', 'w', newline='') as f:
    writer = csv.writer(f, delimiter=';')
    writer.writerow(headers)
    writer.writerows(rows)

conn.close()
