"""
STEP 4: Load Cleaned Data into MySQL
File: step4_load_to_mysql.py
Run: python step4_load_to_mysql.py

BEFORE RUNNING:
  1. Install MySQL: https://dev.mysql.com/downloads/installer/
  2. Open MySQL Workbench → run sql/create_database.sql
  3. Update DB_PASSWORD below with your MySQL root password
"""

import pandas as pd
from sqlalchemy import create_engine, text

df = pd.read_csv('data/finance_data_cleaned.csv')
print(f"Loaded {len(df)} rows from cleaned CSV")

engine = create_engine(
    "mysql+mysqlconnector://",
    connect_args={
        "host": "localhost",
        "user": "root",
        "password": "Ankit@170525",
        "database": "finance_db"
    }
)

try:
    with engine.connect() as conn:
        conn.execute(text("SELECT 1"))
    print("✅ MySQL connection successful")
except Exception as e:
    print(f"❌ Connection failed: {e}")
    exit(1)

df.to_sql('transactions', con=engine, if_exists='replace', index=False, chunksize=500)
print(f"✅ Data loaded! Rows inserted: {len(df)}")
