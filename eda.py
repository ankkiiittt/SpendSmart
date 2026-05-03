"""
STEP 3: Exploratory Data Analysis (EDA)
File: step3_eda.py
Run: python step3_eda.py
Charts saved to: visuals/
"""

import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import seaborn as sns
import os

os.makedirs('visuals', exist_ok=True)

df = pd.read_csv('data/finance_data_cleaned.csv')
df['date'] = pd.to_datetime(df['date'])

expenses = df[df['type'] == 'Expense']
income   = df[df['type'] == 'Income']

sns.set_theme(style='whitegrid', palette='muted')
plt.rcParams.update({'font.family': 'DejaVu Sans', 'figure.dpi': 120})


# ── Chart 1: Spending by Category ─────────────────────────────
fig, ax = plt.subplots(figsize=(10, 5))
cat_spend = expenses.groupby('category')['amount'].sum().sort_values(ascending=False)
bars = ax.bar(cat_spend.index, cat_spend.values, color=sns.color_palette('Blues_d', len(cat_spend)))
ax.set_title('Total Spending by Category', fontsize=14, fontweight='bold', pad=12)
ax.set_xlabel('Category')
ax.set_ylabel('Amount (₹)')
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f'₹{x:,.0f}'))
plt.xticks(rotation=30, ha='right')
for bar in bars:
    ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 200,
            f'₹{bar.get_height():,.0f}', ha='center', va='bottom', fontsize=8)
plt.tight_layout()
plt.savefig('visuals/chart1_category_spend.png')
plt.close()
print("✅ Chart 1 saved: visuals/chart1_category_spend.png")


# ── Chart 2: Monthly Income vs Expense ────────────────────────
monthly = df.groupby(['month', 'type'])['amount'].sum().unstack(fill_value=0)
monthly = monthly.sort_index()

fig, ax = plt.subplots(figsize=(13, 5))
x = range(len(monthly))
width = 0.35
ax.bar([i - width/2 for i in x], monthly.get('Income', 0), width, label='Income', color='#2ecc71')
ax.bar([i + width/2 for i in x], monthly.get('Expense', 0), width, label='Expense', color='#e74c3c')
ax.set_xticks(list(x))
ax.set_xticklabels(monthly.index, rotation=45, ha='right', fontsize=8)
ax.set_title('Monthly Income vs Expense', fontsize=14, fontweight='bold', pad=12)
ax.set_ylabel('Amount (₹)')
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda v, _: f'₹{v:,.0f}'))
ax.legend()
plt.tight_layout()
plt.savefig('visuals/chart2_monthly_income_expense.png')
plt.close()
print("✅ Chart 2 saved: visuals/chart2_monthly_income_expense.png")


# ── Chart 3: Monthly Savings ───────────────────────────────────
monthly_inc = income.groupby('month')['amount'].sum()
monthly_exp = expenses.groupby('month')['amount'].sum()
savings = (monthly_inc - monthly_exp).fillna(0).sort_index()

fig, ax = plt.subplots(figsize=(13, 4))
colors = ['#27ae60' if v >= 0 else '#c0392b' for v in savings.values]
ax.bar(savings.index, savings.values, color=colors)
ax.axhline(0, color='black', linewidth=0.8, linestyle='--')
ax.set_title('Monthly Savings (Income − Expense)', fontsize=14, fontweight='bold', pad=12)
ax.set_ylabel('Savings (₹)')
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda v, _: f'₹{v:,.0f}'))
plt.xticks(rotation=45, ha='right', fontsize=8)
plt.tight_layout()
plt.savefig('visuals/chart3_monthly_savings.png')
plt.close()
print("✅ Chart 3 saved: visuals/chart3_monthly_savings.png")


# ── Chart 4: Payment Mode Distribution ────────────────────────
fig, ax = plt.subplots(figsize=(7, 5))
mode_counts = expenses['payment_mode'].value_counts()
ax.pie(mode_counts.values, labels=mode_counts.index, autopct='%1.1f%%',
       colors=sns.color_palette('pastel'), startangle=140)
ax.set_title('Payment Mode Distribution', fontsize=14, fontweight='bold')
plt.tight_layout()
plt.savefig('visuals/chart4_payment_mode.png')
plt.close()
print("✅ Chart 4 saved: visuals/chart4_payment_mode.png")


# ── Chart 5: Spending Heatmap (Weekday vs Month) ──────────────
pivot = expenses.groupby(['month', 'weekday'])['amount'].sum().unstack(fill_value=0)
day_order = ['Monday','Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday']
pivot = pivot.reindex(columns=[d for d in day_order if d in pivot.columns])

fig, ax = plt.subplots(figsize=(12, 6))
sns.heatmap(pivot, cmap='YlOrRd', ax=ax, linewidths=0.5, fmt='.0f',
            cbar_kws={'label': 'Total Amount (₹)'})
ax.set_title('Spending Heatmap: Month × Weekday', fontsize=14, fontweight='bold', pad=12)
ax.set_xlabel('Day of Week')
ax.set_ylabel('Month')
plt.tight_layout()
plt.savefig('visuals/chart5_heatmap.png')
plt.close()
print("✅ Chart 5 saved: visuals/chart5_heatmap.png")


# ── Summary Stats ──────────────────────────────────────────────
print("\n" + "="*50)
print("📊 KEY SUMMARY STATS")
print("="*50)
print(f"Total Income  : ₹{income['amount'].sum():>12,.2f}")
print(f"Total Expense : ₹{expenses['amount'].sum():>12,.2f}")
print(f"Net Savings   : ₹{(income['amount'].sum() - expenses['amount'].sum()):>12,.2f}")
print(f"Avg Monthly Expense: ₹{expenses.groupby('month')['amount'].sum().mean():,.2f}")
print(f"\nTop Spending Category: {cat_spend.idxmax()} (₹{cat_spend.max():,.2f})")
print("="*50)
