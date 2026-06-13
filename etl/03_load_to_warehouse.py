import pandas as pd
from sqlalchemy import create_engine
from decouple import config

# --------------------------------
# DATABASE CONNECTION
# --------------------------------

DB_HOST = config("DB_HOST")
DB_PORT = config("DB_PORT")
DB_NAME = config("DB_NAME")
DB_USER = config("DB_USER")
DB_PASSWORD = config("DB_PASSWORD")

engine = create_engine(
    f"postgresql+psycopg2://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
)

print("Connected to PostgreSQL")

# --------------------------------
# LOAD CSV FILES
# --------------------------------

companies = pd.read_csv("data/clean/companies.csv")
balancesheet = pd.read_csv("data/clean/balancesheet.csv")
profitloss = pd.read_csv("data/clean/profitandloss.csv")
cashflow = pd.read_csv("data/clean/cashflow.csv")

valid_companies = set(companies["id"])

balancesheet = balancesheet[
    balancesheet["company_id"].isin(valid_companies)
]

profitloss = profitloss[
    profitloss["company_id"].isin(valid_companies)
]

cashflow = cashflow[
    cashflow["company_id"].isin(valid_companies)
]

print("Filtered records with missing company master data")

print("CSV files loaded")

# --------------------------------
# DIM COMPANY
# --------------------------------

dim_company = companies[
    [
        "id",
        "company_name",
        "company_logo",
        "website",
        "nse_profile",
        "bse_profile",
        "face_value",
        "book_value",
        "about_company",
    ]
].copy()

dim_company.columns = [
    "symbol",
    "company_name",
    "company_logo",
    "website",
    "nse_url",
    "bse_url",
    "face_value",
    "book_value",
    "about_company",
]

# dim_company.to_sql(
#     "dim_company",
#     engine,
#     if_exists="append",
#     index=False
# )

# print("dim_company loaded")

# --------------------------------
# DIM YEAR
# --------------------------------

years = pd.concat(
    [
        balancesheet["year"],
        profitloss["year"],
        cashflow["year"]
    ]
)

years = (
    years
    .dropna()
    .astype(str)
    .str.strip()
    .drop_duplicates()
)

dim_year = pd.DataFrame()

dim_year["year_label"] = years
dim_year["fiscal_year"] = (
    years.astype(str)
    .str.extract(r'(\d{2,4})')[0]
)

dim_year["fiscal_year"] = pd.to_numeric(
    dim_year["fiscal_year"],
    errors="coerce"
)

dim_year["sort_order"] = range(
    1,
    len(dim_year) + 1
)

dim_year["quarter"] = "Q4"
dim_year["is_ttm"] = False
dim_year["is_half_year"] = False

dim_year = dim_year.drop_duplicates(
    subset=["year_label"]
)

dim_year.to_sql(
    "dim_year",
    engine,
    if_exists="append",
    index=False
)

print("dim_year loaded")

# --------------------------------
# READ YEAR LOOKUP
# --------------------------------

year_lookup = pd.read_sql(
    "SELECT year_id, year_label FROM dim_year",
    engine
)

# --------------------------------
# FACT BALANCE SHEET
# --------------------------------

bs = balancesheet.copy()

bs = bs.merge(
    year_lookup,
    left_on="year",
    right_on="year_label",
    how="left"
)

bs["debt_to_equity"] = (
    bs["borrowings"]
    /
    (bs["equity_capital"] + bs["reserves"])
)

bs["equity_ratio"] = (
    (bs["equity_capital"] + bs["reserves"])
    /
    bs["total_assets"]
)

fact_bs = bs[
    [
        "company_id",
        "year_id",
        "equity_capital",
        "reserves",
        "borrowings",
        "other_liabilities",
        "total_liabilities",
        "fixed_assets",
        "investments",
        "other_asset",
        "total_assets",
        "debt_to_equity",
        "equity_ratio"
    ]
].copy()

fact_bs.columns = [
    "symbol",
    "year_id",
    "equity_capital",
    "reserves",
    "borrowings",
    "other_liabilities",
    "total_liabilities",
    "fixed_assets",
    "investments",
    "other_assets",
    "total_assets",
    "debt_to_equity",
    "equity_ratio"
]

fact_bs.to_sql(
    "fact_balance_sheet",
    engine,
    if_exists="append",
    index=False
)

print("fact_balance_sheet loaded")

# --------------------------------
# FACT PROFIT LOSS
# --------------------------------

pl = profitloss.copy()

pl = pl.merge(
    year_lookup,
    left_on="year",
    right_on="year_label",
    how="left"
)

pl["net_profit_margin_pct"] = (
    pl["net_profit"] / pl["sales"]
) * 100

pl["expense_ratio_pct"] = (
    pl["expenses"] / pl["sales"]
) * 100

pl["interest_coverage"] = (
    pl["operating_profit"]
    /
    pl["interest"].replace(0, 1)
)

fact_pl = pl[
    [
        "company_id",
        "year_id",
        "sales",
        "expenses",
        "operating_profit",
        "opm_percentage",
        "interest",
        "depreciation",
        "net_profit",
        "eps",
        "dividend_payout",
        "net_profit_margin_pct",
        "expense_ratio_pct",
        "interest_coverage"
    ]
]

fact_pl.columns = [
    "symbol",
    "year_id",
    "sales",
    "expenses",
    "operating_profit",
    "opm_pct",
    "interest",
    "depreciation",
    "net_profit",
    "eps",
    "dividend_payout_pct",
    "net_profit_margin_pct",
    "expense_ratio_pct",
    "interest_coverage"
]
fact_pl = fact_pl.drop_duplicates(subset=["symbol", "year_id"])

fact_pl.to_sql(
    "fact_profit_loss",
    engine,
    if_exists="append",
    index=False
)

print("fact_profit_loss loaded")

# --------------------------------
# FACT CASH FLOW
# --------------------------------

cf = cashflow.copy()

cf = cf.merge(
    year_lookup,
    left_on="year",
    right_on="year_label",
    how="left"
)

cf["free_cash_flow"] = (
    cf["operating_activity"]
    +
    cf["investing_activity"]
)

fact_cf = cf[
    [
        "company_id",
        "year_id",
        "operating_activity",
        "investing_activity",
        "financing_activity",
        "net_cash_flow",
        "free_cash_flow"
    ]
]

fact_cf.columns = [
    "symbol",
    "year_id",
    "operating_activity",
    "investing_activity",
    "financing_activity",
    "net_cash_flow",
    "free_cash_flow"
]

fact_cf.to_sql(
    "fact_cash_flow",
    engine,
    if_exists="append",
    index=False
)

print("fact_cash_flow loaded")

print("\nWarehouse load completed successfully")