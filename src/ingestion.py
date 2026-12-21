import pandas as pd
import os

RAW_DIR = "data/raw"
PROCESSED_DIR = "data/processed"

def clean_billing_data(df):
    df = df.drop_duplicates()
    for col in df.select_dtypes(include="object").columns:
        df[col] = df[col].fillna("unknown")
    for col in df.select_dtypes(include="number").columns:
        df[col] = df[col].fillna(0)
    return df

def convert_csv_to_parquet(csv_name, parquet_name):
    csv_path = os.path.join(RAW_DIR, csv_name)
    parquet_path = os.path.join(PROCESSED_DIR, parquet_name)
    if not os.path.exists(csv_path):
        print(f"File not found: {csv_path}")
        return
    print(f"Reading {csv_path}...")
    df = pd.read_csv(csv_path)
    print(f"Rows before cleaning: {len(df)}")
    df = clean_billing_data(df)
    print(f"Rows after cleaning: {len(df)}")
    os.makedirs(PROCESSED_DIR, exist_ok=True)
    df.to_parquet(parquet_path, index=False)
    print(f"Saved to {parquet_path}")

if __name__ == "__main__":
    convert_csv_to_parquet("aws_cur_mock.csv", "aws_cur.parquet")
    convert_csv_to_parquet("azure_billing_mock.csv", "azure_billing.parquet")
    print("Billing ingestion completed successfully")
