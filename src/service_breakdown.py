import pandas as pd
import os

def service_wise_breakdown(file_path, service_column, cost_column):
    """Calculate service-wise cloud cost breakdown"""
    if not os.path.exists(file_path):
        print(f"File not found: {file_path}")
        return

    df = pd.read_parquet(file_path)
    print(f"\nService Breakdown: {file_path}")

    if service_column not in df.columns or cost_column not in df.columns:
        print("Required columns not found")
        print(f"Available columns: {list(df.columns)}")
        return

    summary = df.groupby(service_column)[cost_column].sum()
    summary = summary.sort_values(ascending=False)

    for service, cost in summary.items():
        print(f"{service}: {cost:.2f} USD")

    print(f"Total services: {len(summary)}")

if __name__ == "__main__":
    service_wise_breakdown(
        "data/processed/aws_cur.parquet",
        "product/ProductName",
        "lineItem/UnblendedCost"
    )
    service_wise_breakdown(
        "data/processed/azure_billing.parquet",
        "ServiceName",
        "CostInBillingCurrency"
    )
    print("\nService-wise breakdown completed")
