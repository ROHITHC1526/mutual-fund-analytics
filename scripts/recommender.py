import pandas as pd

fund = pd.read_csv(
    "data/processed/01_fund_master_clean.csv"
)

performance = pd.read_csv(
    "data/processed/07_scheme_performance_clean.csv"
)

data = performance.merge(
    fund[
        [
            "amfi_code",
            "scheme_name",
            "risk_category"
        ]
    ],
    on="amfi_code"
)

print(data.columns)

risk = input(
    "Enter Risk Appetite (Low/Moderate/High): "
)

recommend = (
    data[
        data["risk_category"]
        .str.lower()
        ==
        risk.lower()
    ]
    .sort_values(
        "return_5yr_pct",
        ascending=False
    )
    .head(3)
)

print("\nTop 3 Recommended Funds:\n")

print(
    recommend[
        [
            "scheme_name_y",
            "return_5yr_pct",
            "risk_category"
        ]
    ]
)