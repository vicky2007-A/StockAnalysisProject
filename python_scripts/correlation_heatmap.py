import pandas as pd
import os
import seaborn as sns
import matplotlib.pyplot as plt

folder = "cleaned_data"

all_stocks = []

for file in os.listdir(folder):

    if file.endswith(".csv"):

        path = os.path.join(folder, file)

        df = pd.read_csv(path)

        ticker = file.replace(".csv", "")

        stock_df = df[["date", "close"]].copy()

        stock_df.rename(
            columns={"close": ticker},
            inplace=True
        )

        all_stocks.append(stock_df)

merged_df = all_stocks[0]

for stock in all_stocks[1:]:

    merged_df = pd.merge(
        merged_df,
        stock,
        on="date",
        how="inner"
    )

corr_matrix = merged_df.drop(
    columns=["date"]
).corr()

plt.figure(figsize=(15,12))

sns.heatmap(
    corr_matrix,
    cmap="coolwarm"
)

plt.title("Stock Price Correlation Heatmap")

plt.tight_layout()

plt.savefig("correlation_heatmap.png")

print("Correlation Heatmap Saved Successfully")
