import pandas as pd
import os

def validate_parquet_file(file_path):
    """Validate processed Parquet file quality"""
    if not os.path.exists(file_path):
        print(f"Missing file: {file_path}")
        return False

    df = pd.read_parquet(file_path)
    print(f"\nValidating: {file_path}")
    print(f"Total rows: {len(df)}")
    print(f"Total columns: {len(df.columns)}")
    print(f"Null values: {df.isnull().sum().sum()}")
    print(f"Duplicate rows: {df.duplicated().sum()}")

    if len(df) == 0:
        print("Warning: File is empty")
        return False

    print("Validation passed successfully")
    return True

if __name__ == "__main__":
    validate_parquet_file("data/processed/aws_cur.parquet")
    validate_parquet_file("data/processed/azure_billing.parquet")
    print("\nData validation completed for FinOpsFlow")
