import pandas as pd
import os

# Fund Master
fund = pd.read_csv("data/raw/01_fund_master.csv")

# NAV History
nav = pd.read_csv("data/raw/02_nav_history.csv")

nav["date"] = pd.to_datetime(nav["date"])
nav = nav.sort_values(["amfi_code","date"])
nav = nav.drop_duplicates()
nav = nav[nav["nav"] > 0]

# Investor Transactions
txn = pd.read_csv("data/raw/08_investor_transactions.csv")

txn["transaction_type"] = txn["transaction_type"].str.title()

txn = txn[txn["amount_inr"] > 0]

txn["transaction_date"] = pd.to_datetime(
    txn["transaction_date"]
)

# Scheme Performance
perf = pd.read_csv(
    "data/raw/07_scheme_performance.csv"
)

perf = perf[
    (perf["expense_ratio_pct"] >= 0.1)
    &
    (perf["expense_ratio_pct"] <= 2.5)
]

# Save cleaned files

fund.to_csv(
    "data/processed/01_fund_master_clean.csv",
    index=False
)

nav.to_csv(
    "data/processed/02_nav_history_clean.csv",
    index=False
)

txn.to_csv(
    "data/processed/08_investor_transactions_clean.csv",
    index=False
)

perf.to_csv(
    "data/processed/07_scheme_performance_clean.csv",
    index=False
)

print("Cleaning Completed")