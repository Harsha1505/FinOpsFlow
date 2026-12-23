import pandas as pd
import os

def print_cost_summary(file_path, cost_column):
    """Print total cloud cost summary from processed data"""
    if not os.path.exists(file_path):
        print(f"File not found: {file_path}")
        return

    df = pd.read_parquet(file_path)
    print(f"\nCost Summary: {file_path}")
    print(f"Total records: {len(df)}")

    if cost_column in df.columns:
        total_cost = df[cost_column].sum()
        avg_cost = df[cost_column].mean()
        print(f"Total cost: {total_cost:.2f} USD")
        print(f"Average cost per record: {avg_cost:.4f} USD")
    else:
        print(f"Cost column not found: {cost_column}")
        print(f"Available columns: {list(df.columns)}")

if __name__ == "__main__":
    print_cost_summary("data/processed/aws_cur.parquet", "lineItem/UnblendedCost")
    print_cost_summary("data/processed/azure_billing.parquet", "CostInBillingCurrency")
    print("\nFinOpsFlow cost summary completed")
