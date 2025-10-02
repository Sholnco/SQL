SELECT * FROM Customers LIMIT 5;
SELECT 
    SUM(CASE WHEN c.age < 40 THEN t.amount_spent ELSE 0 END) AS total_spent_below_40
FROM Customers c
JOIN Transactions t ON c.customer_id = t.customer_id;

CREATE INDEX idx_transaction_date
ON Transactions(transaction_date);

DROP INDEX IF EXISTS idx_transaction_date;

SELECT 
    c.customer_id,
    c.customer_name,
    SUM(t.amount_spent) AS total_sales,
    COUNT(t.transaction_id) AS num_transactions
FROM Customers c
JOIN Transactions t ON c.customer_id = t.customer_id
GROUP BY c.customer_id, c.customer_name
ORDER BY total_sales DESC;

EXPLAIN QUERY PLAN
SELECT 
    c.customer_id,
    c.customer_name,
    SUM(t.amount_spent) AS total_sales,
    COUNT(t.transaction_id) AS num_transactions
FROM Customers c
JOIN Transactions t ON c.customer_id = t.customer_id
GROUP BY c.customer_id, c.customer_name
ORDER BY total_sales DESC;


