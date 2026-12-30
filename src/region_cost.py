import pandas as pd
import os

def region_wise_cost(file_path, region_column, cost_column):
    """Calculate region-wise cloud cost distribution"""
    if not os.path.exists(file_path):
        print(f"File not found: {file_path}")
        return

    df = pd.read_parquet(file_path)
    print(f"\nRegion-wise Cost: {file_path}")

    if region_column not in df.columns or cost_column not in df.columns:
        print("Required columns not found")
        print(f"Available columns: {list(df.columns)}")
        return

    summary = df.groupby(region_column)[cost_column].sum()
    summary = summary.sort_values(ascending=False)

    for region, cost in summary.items():
        print(f"{region}: {cost:.2f} USD")

    print(f"Total regions: {len(summary)}")
    print(f"Highest cost region: {summary.index[0]}")

if __name__ == "__main__":
    region_wise_cost(
        "data/processed/aws_cur.parquet",
        "product/region",
        "lineItem/UnblendedCost"
    )
    region_wise_cost(
        "data/processed/azure_billing.parquet",
        "ResourceLocation",
        "CostInBillingCurrency"
    )
    print("\nRegion-wise cost analysis completed")
