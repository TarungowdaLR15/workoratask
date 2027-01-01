import os

import matplotlib.pyplot as plt
import pandas as pd


BASE_DIR = os.path.dirname(os.path.abspath(__file__))
RAW_FILE = os.path.join(BASE_DIR, "python_expenses_messy_v1.csv")
CLEAN_FILE = os.path.join(BASE_DIR, "python_expenses_clean.csv")
FIX_LOG_FILE = os.path.join(BASE_DIR, "fix-log.csv")
MONTHLY_CHART = os.path.join(BASE_DIR, "chart-monthly-total.png")
CATEGORY_CHART = os.path.join(BASE_DIR, "chart-category-share.png")

CATEGORIES = [
    "Bills",
    "Entertainment",
    "Food",
    "Groceries",
    "Health",
    "Rent",
    "Shopping",
    "Travel",
]

fixes = []


def log_fix(step, rows, what):
    fixes.append({"step": step, "rows": int(rows), "fix": what})


raw = pd.read_csv(RAW_FILE, dtype=str, keep_default_na=False)
df = raw.copy()

stripped = df.apply(lambda column: column.str.strip())
log_fix(
    "spaces",
    (df != stripped).any(axis=1).sum(),
    'Removed spaces around values, such as "Food "',
)
df = stripped

iso = pd.to_datetime(df["date"], format="%Y-%m-%d", errors="coerce")
slashes = pd.to_datetime(df["date"], format="%d/%m/%Y", errors="coerce")
words = pd.to_datetime(df["date"], format="%d %b %Y", errors="coerce")
before_dates = df["date"].copy()
dates = iso.fillna(slashes).fillna(words)
log_fix("dates", (before_dates.notna() & dates.notna()).sum(), "Read ISO, day-first slash, and written-month date formats")
df["date"] = dates

before_amount = df["amount"].copy()
text = df["amount"].str.replace("Rs", "", regex=False).str.replace(",", "", regex=False).str.strip()
amounts = pd.to_numeric(text, errors="coerce")
log_fix(
    "amounts",
    (before_amount != text).sum(),
    'Removed "Rs" and thousands commas, then converted text to numbers',
)
df["amount"] = amounts

CATEGORY_FIXES = {
    "Bill": "Bills",
    "Entertainmnt": "Entertainment",
    "Fod": "Food",
    "Grocery": "Groceries",
    "Grocries": "Groceries",
    "Medical": "Health",
    "Shoping": "Shopping",
    "Travl": "Travel",
    "Transport": "Travel",
    "Utilities": "Bills",
}
before = df["category"].copy()
df["category"] = df["category"].str.title().replace(CATEGORY_FIXES)
log_fix(
    "categories",
    (before != df["category"]).sum(),
    "Fixed capitals and misspellings, and mapped Utilities to Bills, Transport to Travel, and Medical to Health",
)

before_missing = len(df)
df = df.dropna(subset=["amount"])
log_fix("missing amounts", before_missing - len(df), "Dropped rows with blank or non-numeric amounts")

before_duplicates = len(df)
df = df.drop_duplicates()
log_fix("duplicates", before_duplicates - len(df), "Dropped exact duplicate expense rows")

df = df.sort_values("date", kind="stable").reset_index(drop=True)
df.to_csv(CLEAN_FILE, index=False, date_format="%Y-%m-%d", float_format="%.2f")
pd.DataFrame(fixes).to_csv(FIX_LOG_FILE, index=False)

by_month = df.groupby(df["date"].dt.to_period("M"))["amount"].sum()
by_category = df.groupby("category")["amount"].sum().sort_values(ascending=False)
share = (by_category / by_category.sum() * 100).round(1)

fig, ax = plt.subplots(figsize=(8, 4))
bars = ax.bar(by_month.index.astype(str), by_month.values)
ax.bar_label(bars, labels=[f"{value:,.0f}" for value in by_month.values], padding=3)
ax.set_title("Monthly Spending in August-November 2026")
ax.set_xlabel("Month")
ax.set_ylabel("Amount (Rs)")
ax.tick_params(axis="x", rotation=30)
fig.tight_layout()
fig.savefig(MONTHLY_CHART, dpi=150)
plt.close(fig)

share_sorted = share.sort_values(ascending=True)
fig, ax = plt.subplots(figsize=(8, 4.5))
bars = ax.barh(share_sorted.index, share_sorted.values)
ax.bar_label(bars, labels=[f"{value:.1f}% " for value in share_sorted.values], padding=3)
ax.set_title("Share of Spending by Category, August-November 2026")
ax.set_xlabel("Share of total spending (%)")
ax.set_xlim(0, max(share_sorted.values) * 1.18)
fig.tight_layout()
fig.savefig(CATEGORY_CHART, dpi=150)
plt.close(fig)

print(df.shape)
print(df["amount"].sum())
print(by_month)
print(by_category)
print(share)
