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
