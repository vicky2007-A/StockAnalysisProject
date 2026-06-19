import pandas as pd
import os

folder = "cleaned_data"

green = 0
red = 0

all_prices = []
all_volumes = []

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

        if yearly_return > 0:
            green += 1
        else:
            red += 1

        all_prices.extend(df["close"].tolist())
        all_volumes.extend(df["volume"].tolist())

avg_price = sum(all_prices) / len(all_prices)
avg_volume = sum(all_volumes) / len(all_volumes)

print("\nMARKET SUMMARY\n")

print("Green Stocks :", green)
print("Red Stocks   :", red)
print("Average Price :", round(avg_price, 2))
print("Average Volume:", round(avg_volume, 2))