import pandas as pd
import os

input_folder = "csv_files"
output_folder = "cleaned_data"

os.makedirs(output_folder, exist_ok=True)

for file in os.listdir(input_folder):

    if file.endswith(".csv"):

        file_path = os.path.join(input_folder, file)

        df = pd.read_csv(file_path)

        # Remove duplicates
        df = df.drop_duplicates()

        # Remove null values
        df = df.dropna()

        # Convert date column
        df["date"] = pd.to_datetime(df["date"])

        # Sort by date
        df = df.sort_values("date")

        output_path = os.path.join(output_folder, file)

        df.to_csv(output_path, index=False)

print("Data Cleaning Completed")