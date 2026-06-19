import pandas as pd
import os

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

print("\nTOP 10 MOST VOLATILE STOCKS\n")
print(top10)