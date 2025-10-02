CREATE INDEX IF NOT EXISTS idx_transactions_customer ON Transactions(customer_id);
CREATE INDEX IF NOT EXISTS idx_transaction_date ON Transactions(transaction_date);
CREATE INDEX IF NOT EXISTS idx_customers_customer ON Customers(customer_id);