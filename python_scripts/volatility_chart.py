import pandas as pd
import os
import matplotlib.pyplot as plt

folder = "cleaned_data"

volatility_data = []

for file in os.listdir(folder):

    if file.endswith(".csv"):

        path = os.path.join(folder, file)

        df = pd.read_csv(path)

        df["Daily_Return"] = df["close"].pct_change()

        volatility = df["Daily_Return"].std()

        volatility_data.append([
            file.replace(".csv", ""),
            volatility
        ])

result_df = pd.DataFrame(
    volatility_data,
    columns=["Ticker", "Volatility"]
)

top10 = result_df.sort_values(
    "Volatility",
    ascending=False
).head(10)

plt.figure(figsize=(10,5))
plt.bar(top10["Ticker"], top10["Volatility"])

plt.title("Top 10 Most Volatile Stocks")
plt.xlabel("Ticker")
plt.ylabel("Volatility")

plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig("volatility_chart.png")

print("Chart Saved Successfully") 