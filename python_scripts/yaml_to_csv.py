import os
import yaml
import pandas as pd

data_folder = "data"

stock_data = {}

for month_folder in os.listdir(data_folder):

    month_path = os.path.join(data_folder, month_folder)

    if not os.path.isdir(month_path):
        continue

    for file in os.listdir(month_path):

        if not file.endswith(".yaml"):
            continue

        file_path = os.path.join(month_path, file)

        with open(file_path, "r") as f:
            records = yaml.safe_load(f)

        for record in records:

            ticker = record["Ticker"]

            if ticker not in stock_data:
                stock_data[ticker] = []

            stock_data[ticker].append(record)

os.makedirs("csv_files", exist_ok=True)

for ticker, rows in stock_data.items():

    df = pd.DataFrame(rows)

    csv_path = os.path.join(
        "csv_files",
        f"{ticker}.csv"
    )

    df.to_csv(csv_path, index=False)

print("CSV Files Created Successfully")
print("Total Stocks:", len(stock_data))