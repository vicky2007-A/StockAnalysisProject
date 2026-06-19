import pandas as pd
import os
import matplotlib.pyplot as plt

sector_df = pd.read_csv("Sector_data - Sheet1.csv")

folder = "cleaned_data"

results = []

for file in os.listdir(folder):

    if file.endswith(".csv"):

        path = os.path.join(folder, file)

        df = pd.read_csv(path)

        first_close = df["close"].iloc[0]
        last_close = df["close"].iloc[-1]

        yearly_return = (
            (last_close - first_close)
            / first_close
        ) * 100

        ticker = file.replace(".csv", "")

        results.append([
            ticker,
            yearly_return
        ])

returns_df = pd.DataFrame(
    results,
    columns=["Ticker", "Yearly_Return"]
)

sector_df["Ticker"] = (
    sector_df["Symbol"]
    .str.split(":")
    .str[-1]
    .str.strip()
)

merged_df = pd.merge(
    returns_df,
    sector_df,
    on="Ticker"
)

sector_performance = (
    merged_df
    .groupby("sector")["Yearly_Return"]
    .mean()
    .sort_values(ascending=False)
)

plt.figure(figsize=(12,6))

sector_performance.plot(kind="bar")

plt.title("Average Yearly Return by Sector")
plt.xlabel("Sector")
plt.ylabel("Average Return (%)")

plt.tight_layout()

plt.savefig("sector_performance_chart.png")

print("Sector Chart Saved Successfully")