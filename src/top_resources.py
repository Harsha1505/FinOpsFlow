import pandas as pd
import os

def top_cost_resources(file_path, resource_column, cost_column, top_n=5):
    """Find top resources by cloud cost"""
    if not os.path.exists(file_path):
        print(f"File not found: {file_path}")
        return

    df = pd.read_parquet(file_path)
    print(f"\nTop {top_n} Resources: {file_path}")

    if resource_column not in df.columns or cost_column not in df.columns:
        print("Required columns not found")
        print(f"Available columns: {list(df.columns)}")
        return

    summary = df.groupby(resource_column)[cost_column].sum()
    summary = summary.sort_values(ascending=False).head(top_n)

    for resource, cost in summary.items():
        print(f"{resource}: {cost:.2f} USD")

    print(f"Total cost of top {top_n}: {summary.sum():.2f} USD")

if __name__ == "__main__":
    top_cost_resources(
        "data/processed/aws_cur.parquet",
        "lineItem/ResourceId",
        "lineItem/UnblendedCost"
    )
    top_cost_resources(
        "data/processed/azure_billing.parquet",
        "ResourceGroup",
        "CostInBillingCurrency"
    )
    print("\nTop resources analysis completed")
