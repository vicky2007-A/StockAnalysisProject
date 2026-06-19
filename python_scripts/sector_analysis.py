import pandas as pd
import os

# Sector CSV
sector_df = pd.read_csv("Sector_data - Sheet1.csv")

folder = "cleaned_data"

results = []

# Calculate yearly return for each stock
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

# Extract ticker from Symbol column
sector_df["Ticker"] = (
    sector_df["Symbol"]
    .str.split(":")
    .str[-1]
    .str.strip()
)

# Merge stock returns with sector data
merged_df = pd.merge(
    returns_df,
    sector_df,
    on="Ticker",
    how="inner"
)

# Sector-wise average return
sector_performance = (
    merged_df
    .groupby("sector")["Yearly_Return"]
    .mean()
    .sort_values(ascending=False)
)

print("\nSECTOR PERFORMANCE\n")
print(sector_performance.round(2))