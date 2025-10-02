-- total sales & number transactions per customer (before indexes)
SELECT 
  c.customer_id,
  c.name,
  SUM(t.amount_spent) AS total_sales,
  COUNT(t.transaction_id) AS total_transactions
FROM Customers c
JOIN Transactions t
  ON c.customer_id = t.customer_id
GROUP BY c.customer_id, c.name;

