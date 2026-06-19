import pandas as pd
import os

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

        results.append([
            file.replace(".csv", ""),
            yearly_return
        ])

performance_df = pd.DataFrame(
    results,
    columns=["Ticker", "Yearly_Return"]
)

top_green = performance_df.sort_values(
    "Yearly_Return",
    ascending=False
).head(10)

top_red = performance_df.sort_values(
    "Yearly_Return",
    ascending=True
).head(10)

print("\nTOP 10 GREEN STOCKS\n")
print(top_green)

print("\nTOP 10 RED STOCKS\n")
print(top_red)