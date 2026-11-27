"""
ISM2411 Lab 14 - Clean a Messy Sales CSV
Name: Saydie Hendrix

SELF-ASSESSMENT 
1. Filling is the hardest call because the average might not match the missing values, so I'd want to know why they're missing first.

2. Yes, my comments explain why I made each choice, not just what I did.

3. I didn't expect the 9,999 quantity, which would have made the totals way too high.
"""

import pandas as pd

# ---------- Exercise 1: Inspect ----------
df = pd.read_csv("data/messy_sales.csv")

df.info()
print(df.isnull().sum())

# ---------- Exercise 2: Standardize column names ----------
df.columns = df.columns.str.lower().str.replace(" ", "_")
print(list(df.columns))

# ---------- Exercise 3: Handle missing values ----------
print("Shape before:", df.shape)

# Drop rows missing an essential identifier. Without order_id or order_date
# the row can't be tied to a real order, and guessing either would invent data.
df = df.dropna(subset=["order_id", "order_date"])

# quantity_sold may have been read as text, so force it to numeric first.
df["quantity_sold"] = pd.to_numeric(df["quantity_sold"], errors="coerce")


df["quantity_sold"] = df["quantity_sold"].fillna(df["quantity_sold"].mean().round())

print("Shape after:", df.shape)
print(df.isnull().sum())


# ---------- Exercise 4: Fix types ----------
df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")
print("Dates that became NaT:", df["order_date"].isna().sum())

# Strip "$" and "," so "$1,299.00" -> 1299.0 and "-$45.00" -> -45.0
df["unit_price"] = (
    df["unit_price"].astype(str)
    .str.replace("$", "", regex=False)
    .str.replace(",", "", regex=False)
    .astype(float)
)


# (same reasoning as quantity_sold).
df["unit_price"] = df["unit_price"].fillna(df["unit_price"].mean())

df["quantity_sold"] = df["quantity_sold"].astype(int)
df["revenue"] = (df["unit_price"] * df["quantity_sold"]).round(2)
print(df.dtypes)


# ---------- Exercise 5: Check duplicates ----------
print("Duplicate rows:", df.duplicated().sum())
df = df.drop_duplicates()
print("Shape after removing duplicates:", df.shape)


# ---------- Exercise 6: Describe ----------
print(df.describe())

"""
Suspicious statistics:
1. quantity_sold max is 9,999. No real order is that size, so it is a
   placeholder someone typed. I drop these rows below.
2. revenue min is negative. These are returns (money refunded to customers),
   so they are real transactions and I keep them.
(Add a third if you see one, e.g. mean and median far apart in revenue because
a few large orders pull the mean up.)
"""

df = df[df["quantity_sold"] != 9999]
print("Shape after dropping placeholders:", df.shape)


# ---------- Exercise 7: Save ----------
df.to_csv("data/clean_sales.csv", index=False)

check = pd.read_csv("data/clean_sales.csv")
check.info()   

check = pd.read_csv("data/clean_sales.csv", parse_dates=["order_date"])
check.info()  