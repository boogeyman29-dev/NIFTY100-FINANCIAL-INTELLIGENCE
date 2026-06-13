import pandas as pd
from pathlib import Path

RAW_PATH = Path("data/raw")
CLEAN_PATH = Path("data/clean")

CLEAN_PATH.mkdir(exist_ok=True)

files = [
    "companies.xlsx",
    "balancesheet.xlsx",
    "profitandloss.xlsx",
    "cashflow.xlsx",
    "analysis.xlsx",
    "documents.xlsx",
    "prosandcons.xlsx"
]

for file in files:

    file_path = RAW_PATH / file

    df_raw = pd.read_excel(file_path, header=None)

    headers = df_raw.iloc[1].tolist()

    df = df_raw.iloc[2:].copy()

    df.columns = headers

    output_file = CLEAN_PATH / file.replace(".xlsx", ".csv")

    df.to_csv(output_file, index=False)

    print(f"{file} cleaned")
    print(f"Rows: {len(df)}")
    print(f"Columns: {len(df.columns)}")