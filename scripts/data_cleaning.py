import pandas as pd
import os

fund = pd.read_csv("data/raw/01_fund_master.csv")


nav = pd.read_csv("data/raw/02_nav_history.csv")

nav["date"] = pd.to_datetime(nav["date"])
nav = nav.sort_values(["amfi_code","date"])
nav = nav.drop_duplicates()
nav = nav[nav["nav"] > 0]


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
import shutil

shutil.copy(
    "data/raw/03_aum_by_fund_house.csv",
    "data/processed/03_aum_by_fund_house_clean.csv"
)

shutil.copy(
    "data/raw/04_monthly_sip_inflows.csv",
    "data/processed/04_monthly_sip_inflows_clean.csv"
)

shutil.copy(
    "data/raw/05_category_inflows.csv",
    "data/processed/05_category_inflows_clean.csv"
)

shutil.copy(
    "data/raw/06_industry_folio_count.csv",
    "data/processed/06_industry_folio_count_clean.csv"
)

shutil.copy(
    "data/raw/09_portfolio_holdings.csv",
    "data/processed/09_portfolio_holdings_clean.csv"
)

shutil.copy(
    "data/raw/10_benchmark_indices.csv",
    "data/processed/10_benchmark_indices_clean.csv"
)

print("All 10 cleaned datasets created")