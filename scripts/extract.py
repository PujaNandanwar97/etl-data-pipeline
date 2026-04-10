import pandas as pd

def extract_data():
    df = pd.read_csv("data/raw_sales.csv", na_values=[""])
    print("Data Extracted Successfully\n")
    print(df)
    return df