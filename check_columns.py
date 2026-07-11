import pandas as pd

files = [
    "data/flood_data.csv",
    "data/disease_data.csv",
    "data/water_data.csv",
    "data/traffic_data.csv",
    "data/scam_data.csv"
]

for file in files:
    print("\n" + "=" * 60)
    print(file)
    print("=" * 60)

    df = pd.read_csv(file)

    print("Columns:")
    print(df.columns.tolist())

    print("\nShape:", df.shape)