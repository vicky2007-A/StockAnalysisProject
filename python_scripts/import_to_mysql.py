import os
import pandas as pd
from sqlalchemy import create_engine

# MySQL Connection
engine = create_engine(
    "mysql+pymysql://root:Vignesh%231@localhost:3306/stock_analysis"
)

csv_folder = "cleaned_data"

total_rows = 0

if not os.path.exists(csv_folder):
    print(f"ERROR: Folder not found -> {csv_folder}")
    exit()

for file in os.listdir(csv_folder):

    if file.endswith(".csv"):

        try:
            path = os.path.join(csv_folder, file)

            print(f"Importing {file} ...")

            df = pd.read_csv(path)

            df.rename(columns={
                "Ticker": "ticker",
                "close": "close_price",
                "date": "trade_date",
                "high": "high_price",
                "low": "low_price",
                "open": "open_price"
            }, inplace=True)

            required_columns = [
                "ticker",
                "close_price",
                "trade_date",
                "high_price",
                "low_price",
                "month",
                "open_price",
                "volume"
            ]

            df = df[required_columns]

            df["trade_date"] = pd.to_datetime(df["trade_date"])

            df.to_sql(
                name="stock_prices",
                con=engine,
                if_exists="append",
                index=False
            )

            total_rows += len(df)

            print(f"✓ {file} Imported ({len(df)} rows)")

        except Exception as e:
            print(f"✗ Error in {file}")
            print(e)

print("\n========================")
print(f"Total Rows Imported: {total_rows}")
print("========================")