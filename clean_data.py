"""
STEP 2: Clean & Preprocess Data
File: step2_clean_data.py
Run: python step2_clean_data.py
"""

import pandas as pd
import os

# ── Load raw data ──────────────────────────────────────────────
df = pd.read_csv('data/finance_data.csv')
print(f"Raw data loaded: {df.shape[0]} rows, {df.shape[1]} columns")

# ── 1. Fix data types ──────────────────────────────────────────
df['date']   = pd.to_datetime(df['date'])
df['amount'] = pd.to_numeric(df['amount'], errors='coerce')

# ── 2. Drop nulls ──────────────────────────────────────────────
before = len(df)
df.dropna(subset=['date', 'amount', 'category', 'type'], inplace=True)
print(f"Dropped {before - len(df)} null rows")

# ── 3. Remove duplicates ───────────────────────────────────────
before = len(df)
df.drop_duplicates(inplace=True)
print(f"Dropped {before - len(df)} duplicate rows")

# ── 4. Remove negative/zero amounts ───────────────────────────
df = df[df['amount'] > 0]

# ── 5. Standardize text columns ───────────────────────────────
df['category']     = df['category'].str.strip().str.title()
df['type']         = df['type'].str.strip().str.capitalize()
df['payment_mode'] = df['payment_mode'].str.strip()

# ── 6. Feature engineering ────────────────────────────────────
df['month']      = df['date'].dt.to_period('M').astype(str)   # e.g. "2024-05"
df['month_name'] = df['date'].dt.strftime('%b %Y')            # e.g. "May 2024"
df['year']       = df['date'].dt.year
df['quarter']    = df['date'].dt.quarter.apply(lambda q: f"Q{q}")
df['weekday']    = df['date'].dt.day_name()

# ── 7. Save cleaned file ───────────────────────────────────────
os.makedirs('data', exist_ok=True)
df.to_csv('data/finance_data_cleaned.csv', index=False)

print(f"\n✅ Cleaned data saved: data/finance_data_cleaned.csv")
print(f"   Final rows: {len(df)}")
print(f"\nColumn summary:")
print(df.dtypes)
print(f"\nNull check:")
print(df.isnull().sum())
print(f"\nSample:")
print(df.head(5).to_string(index=False))
