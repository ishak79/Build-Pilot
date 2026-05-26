import pandas as pd

df = pd.read_csv("data/raw/student_data.csv")

print("Raw data:")
print(df.head())

df = df.drop_duplicates()

df.to_csv(
    "data/processed/cleaned_data.csv",
    index=False
)

print("Processed file saved")