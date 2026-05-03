"""
STEP 1: Generate Synthetic Finance Data
File: step1_generate_data.py
Run: python step1_generate_data.py
"""

import pandas as pd
import numpy as np
from faker import Faker
import random
import os

fake = Faker('en_IN')  # Indian locale for rupee-style amounts
random.seed(42)
np.random.seed(42)

# Categories with realistic weight distribution
categories = {
    'Food & Dining':     0.25,
    'Rent':              0.20,
    'Transport':         0.10,
    'Shopping':          0.12,
    'Entertainment':     0.08,
    'Health':            0.07,
    'Utilities':         0.08,
    'Education':         0.05,
    'Savings':           0.05,
}

category_names = list(categories.keys())
category_weights = list(categories.values())

# Realistic amount ranges per category
amount_ranges = {
    'Food & Dining':     (100, 1500),
    'Rent':              (5000, 15000),
    'Transport':         (50, 800),
    'Shopping':          (200, 5000),
    'Entertainment':     (100, 2000),
    'Health':            (200, 3000),
    'Utilities':         (300, 2000),
    'Education':         (500, 5000),
    'Savings':           (1000, 10000),
}

data = []

for _ in range(1000):
    category = random.choices(category_names, weights=category_weights)[0]
    min_amt, max_amt = amount_ranges[category]
    amount = round(random.uniform(min_amt, max_amt), 2)

    # Rent and Savings are always expenses/transfers; rest can be expense
    txn_type = 'Expense'
    if random.random() < 0.15:  # 15% chance of income entry
        txn_type = 'Income'
        amount = round(random.uniform(20000, 80000), 2)
        category = 'Salary / Freelance'

    data.append({
        'date':        fake.date_between(start_date='-1y', end_date='today'),
        'category':    category,
        'amount':      amount,
        'type':        txn_type,
        'description': fake.sentence(nb_words=5),
        'payment_mode': random.choice(['UPI', 'Cash', 'Credit Card', 'Debit Card', 'Net Banking']),
    })

df = pd.DataFrame(data)
df['date'] = pd.to_datetime(df['date'])
df = df.sort_values('date').reset_index(drop=True)

# Save to data folder
os.makedirs('data', exist_ok=True)
df.to_csv('data/finance_data.csv', index=False)

print("✅ Dataset created: data/finance_data.csv")
print(f"   Total rows: {len(df)}")
print(f"   Date range: {df['date'].min().date()} → {df['date'].max().date()}")
print(f"\nPreview:")
print(df.head(10).to_string(index=False))
