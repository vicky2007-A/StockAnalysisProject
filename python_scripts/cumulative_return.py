import pandas as pd
import os
import matplotlib.pyplot as plt

folder = "cleaned_data"

stock_returns = []

for file in os.listdir(folder):

    if file.endswith(".csv"):

        path = os.path.join(folder, file)

        df = pd.read_csv(path)

        df["Daily_Return"] = df["close"].pct_change()

        cumulative_return = (
            (1 + df["Daily_Return"]).cumprod().iloc[-1]
        )

        stock_returns.append([
            file.replace(".csv", ""),
            cumulative_return
        ])

result_df = pd.DataFrame(
    stock_returns,
    columns=["Ticker", "Cumulative_Return"]
)

top5 = result_df.sort_values(
    "Cumulative_Return",
    ascending=False
).head(5)

print("\nTOP 5 PERFORMING STOCKS\n")
print(top5)

plt.figure(figsize=(10,5))

for ticker in top5["Ticker"]:

    path = os.path.join(
        folder,
        f"{ticker}.csv"
    )

    df = pd.read_csv(path)

    df["Daily_Return"] = df["close"].pct_change()

    df["Cumulative_Return"] = (
        1 + df["Daily_Return"]
    ).cumprod()

    plt.plot(
        df["Cumulative_Return"],
        label=ticker
    )

plt.title(
    "Top 5 Performing Stocks - Cumulative Return"
)

plt.xlabel("Trading Days")
plt.ylabel("Cumulative Return")

plt.legend()

plt.tight_layout()

plt.savefig("cumulative_return_chart.png")

print("\nChart Saved Successfully")