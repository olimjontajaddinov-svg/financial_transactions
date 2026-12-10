import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

# ==========================================
# 1. MA'LUMOTLARNI YUKLASH VA AUDIT QILISH
# ==========================================
fn = 'dirty_financial_transactions.csv'
df = pd.read_csv(fn)

print("--- Jadval haqida umumiy ma'lumot ---")
df.info()
print("Dublikatlar soni:", df.duplicated().sum())

audit_rows = []
columns = [
    'Transaction_ID', 'Customer_ID', 'Transaction_Date', 'Product_Name',
    'Quantity', 'Price', 'Payment_Method', 'Transaction_Status'
]
hidden_error = {''}
total_rows = len(df)

for col in columns:
    nan_count = df[col].isna().sum()
    normalized = df[col].dropna().astype(str).str.upper().str.strip()
    hidden_problem_count = normalized.isin(hidden_error).sum()
    problem_pct = round(((hidden_problem_count + nan_count) / total_rows) * 100, 2)
    audit_rows.append({
        'Ustun nomi': col,
        'NAN soni': nan_count,
        'Muammolar soni': hidden_problem_count + nan_count,
        'Muammo foizi': problem_pct
    })

audit_df = pd.DataFrame(audit_rows)
print("\n--- Audit natijasi ---")
print(audit_df)

# ==========================================
# 2. MA'LUMOTLARNI TOZALASH
# ==========================================
df = df.replace(list(hidden_error), np.nan)

product_map = {
    # Laptop
    "Lapto": "Laptop", "Lapt": "Laptop", "Lap": "Laptop", "La": "Laptop", "L": "Laptop",
    # Tablet
    "Table": "Tablet", "Tabl": "Tablet", "Tab": "Tablet", "Ta": "Tablet", "T": "Tablet",
    # Smartphone
    "Smartphon": "Smartphone", "Smartpho": "Smartphone", "Smartph": "Smartphone",
    "Smartp": "Smartphone", "Smart": "Smartphone", "Smar": "Smartphone",
    "Sma": "Smartphone", "Sm": "Smartphone", "S": "Smartphone",
    # Headphones
    "Headphone": "Headphones", "Headphon": "Headphones", "Headpho": "Headphones",
    "Headph": "Headphones", "Headp": "Headphones", "Head": "Headphones",
    "Hea": "Headphones", "Hea": "Headphones", "H": "Headphones",
    # Coffee Machine
    "Coffee Machin": "Coffee Machine", "Coffee Machi": "Coffee Machine",
    "Coffee Mach": "Coffee Machine", "Coffee Mac": "Coffee Machine",
    "Coffee Ma": "Coffee Machine", "Coffee M": "Coffee Machine",
    "Coffee ": "Coffee Machine", "Coffee": "Coffee Machine",
    "Coff": "Coffee Machine", "Coffe": "Coffee Machine", "Cof": "Coffee Machine",
    "Co": "Coffee Machine", "C": "Coffee Machine",
}

payment_map = {
    "creditcard": "Credit Card",
    "credit card": "Credit Card",
    "Credit Card": "Credit Card",
    "pay pal": "PayPal",
    "PayPal ": "PayPal",
    "PayPal": "PayPal",
    "Cash": "Cash",
}

status_map = {
    "complete": "Completed",
    "completed": "Completed",
    "Completed": "Completed",
    "Pending": "Pending",
    "Failed": "Failed",
}

df["Product_Name"] = df["Product_Name"].replace(product_map)
df["Payment_Method"] = df["Payment_Method"].replace(payment_map)
df["Transaction_Status"] = df["Transaction_Status"].replace(status_map)

df.drop_duplicates(inplace=True)

df['Quantity'] = pd.to_numeric(df['Quantity'], errors='coerce').abs()
df['Price'] = df['Price'].astype(str).str.replace(r'[\$,]', '', regex=True).str.strip()
df['Price'] = df['Price'].replace({'nan': np.nan, 'None': np.nan, '': np.nan})
df['Price'] = pd.to_numeric(df['Price'], errors='coerce').abs()
df['Transaction_Date'] = pd.to_datetime(df['Transaction_Date'], format='mixed', errors='coerce')

df = df.fillna('unknown')

print("\n--- Tozalangan jadvaldan namuna ---")
print(df.head())
print("Product_Name:", df["Product_Name"].unique())
print("Payment_Method:", df["Payment_Method"].unique())
print("Transaction_Status:", df["Transaction_Status"].unique())
print("Price & Quantity nulls:", df[["Price", "Quantity"]].isna().sum())

df.to_csv('cleaned_financial_transactions.csv', index=False)

# ==========================================
# 3. GRAFIKLAR YARATISH VA SAQLASH
# ==========================================

# --- 1-grafik: Tozalashdan oldin va keyingi muammoli qiymatlar foizi ---
raw_df = pd.read_csv('dirty_financial_transactions.csv')
clean_df = pd.read_csv('cleaned_financial_transactions.csv')

before_pct = raw_df.isna().sum() / len(raw_df) * 100
after_pct = (
    clean_df.replace('unknown', np.nan)
    .isna()
    .sum()
    .reindex(before_pct.index)
    / len(clean_df)
    * 100
)

y_pos = np.arange(len(before_pct))
height = 0.35

fig, ax = plt.subplots(figsize=(9, 5))
ax.barh(y_pos - height / 2, before_pct.values, height, label='Before')
ax.barh(y_pos + height / 2, after_pct.values, height, label='After')

ax.set_yticks(y_pos)
ax.set_yticklabels(before_pct.index)
ax.set_title('Tozalashdan oldin va keyin har bir ustundagi muammoli qiymatlar foizi')
ax.set_xlabel('Muammoli qiymatlar ulushi (%)')
ax.set_ylabel('Ustun')
ax.legend()

plt.tight_layout()
plt.savefig('data_quality_before_after.png', dpi=300, bbox_inches='tight')
plt.show()

# --- 2-grafik: To'lov usullari taqsimoti (Pie Chart) ---
counts = df['Payment_Method'].value_counts()

fig, ax = plt.subplots(figsize=(7, 7))
ax.pie(
    counts.values,
    labels=counts.index,
    autopct='%1.1f%%',
    wedgeprops={'edgecolor': 'white', 'linewidth': 2},
)
ax.set_title('Payment Method Distribution')

plt.tight_layout()
plt.savefig('payment_method_distribution.png', dpi=300, bbox_inches='tight')
plt.show()

# --- 3-grafik: Tranzaksiya holatlari (Bar Chart, 'unknown' siz) ---
status_counts = df['Transaction_Status'].value_counts().drop('unknown', errors='ignore')

fig, ax = plt.subplots(figsize=(8, 6))
ax.bar(status_counts.index, status_counts.values)
ax.set_xlabel('Transaction Status')
ax.set_ylabel('Count')
ax.set_title('Transaction Status Counts')

plt.tight_layout()
plt.savefig('transaction_status_counts.png', dpi=300, bbox_inches='tight')
plt.show()

# --- 4-grafik: Oylar bo'yicha tranzaksiyalar soni (Line Chart) ---
valid_dates = pd.to_datetime(df['Transaction_Date'], errors='coerce').dropna()
monthly_counts = valid_dates.dt.to_period('M').value_counts().sort_index()

x_months = monthly_counts.index.astype(str)
y_counts = monthly_counts.values

fig, ax = plt.subplots(figsize=(10, 5))
ax.plot(x_months, y_counts, marker='o')
ax.set_xlabel('Month')
ax.set_ylabel('Transaction Count')
ax.set_title('Monthly Transaction Count')
plt.xticks(rotation=45, ha='right')

plt.tight_layout()
plt.savefig('monthly_transaction_count.png', dpi=300, bbox_inches='tight')
plt.show()
