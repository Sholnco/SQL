# import_to_sqlite.py
import pandas as pd
import sqlite3
import os

xlsx = "Advanced SQL Queries Assignment 3.xlsx"
out_db = "assignment3.db"

# Read raw sheet with no header - easier for mixed layout
raw = pd.read_excel(xlsx, sheet_name=0, header=None, dtype=str)

# find header rows by looking for known header names
cust_header_idx = raw[raw.apply(lambda r: r.str.lower().eq('customer_id').any(), axis=1)].index
trans_header_idx = raw[raw.apply(lambda r: r.str.lower().eq('transaction_id').any(), axis=1)].index

if len(cust_header_idx) == 0 or len(trans_header_idx) == 0:
    raise SystemExit("Could not find table headers in the sheet. Check file layout.")

cust_h = cust_header_idx[0]
trans_h = trans_header_idx[0]

# Customers block: header row = cust_h, rows between cust_h+1 and trans_h-1
cust_df = raw.iloc[cust_h:trans_h].copy()
cust_df.columns = cust_df.iloc[0].values
cust_df = cust_df[1:].reset_index(drop=True)

# Transactions block: header row = trans_h, rows after trans_h
trans_df = raw.iloc[trans_h:].copy()
trans_df.columns = trans_df.iloc[0].values
trans_df = trans_df[1:].reset_index(drop=True)

# Clean columns: strip whitespace from column names
cust_df.columns = [str(c).strip() for c in cust_df.columns]
trans_df.columns = [str(c).strip() for c in trans_df.columns]

# Drop completely empty rows
cust_df = cust_df.dropna(how='all')
trans_df = trans_df.dropna(how='all')

# Convert types
# registration_date / transaction_date -> datetime
if 'registration_date' in cust_df.columns:
    cust_df['registration_date'] = pd.to_datetime(cust_df['registration_date'], errors='coerce')
if 'transaction_date' in trans_df.columns:
    trans_df['transaction_date'] = pd.to_datetime(trans_df['transaction_date'], errors='coerce')

# numeric conversions
if 'age' in cust_df.columns:
    cust_df['age'] = pd.to_numeric(cust_df['age'], errors='coerce').astype('Int64')
if 'amount_spent' in trans_df.columns:
    trans_df['amount_spent'] = pd.to_numeric(trans_df['amount_spent'], errors='coerce')

# Write to sqlite
if os.path.exists(out_db):
    os.remove(out_db)

conn = sqlite3.connect(out_db)
cust_df.to_sql('Customers', conn, index=False)
trans_df.to_sql('Transactions', conn, index=False)
conn.close()

print(f"Wrote Customers and Transactions to {out_db}")
