import pandas as pd
import os

def environment_wise_cost(file_path, env_column, cost_column):
    """Calculate environment-wise cloud cost like prod dev staging"""
    if not os.path.exists(file_path):
        print(f"File not found: {file_path}")
        return

    df = pd.read_parquet(file_path)
    print(f"\nEnvironment-wise Cost: {file_path}")

    if env_column not in df.columns or cost_column not in df.columns:
        print("Required columns not found")
        print(f"Available columns: {list(df.columns)}")
        return

    df[env_column] = df[env_column].fillna("untagged")
    df[env_column] = df[env_column].replace("", "untagged")

    summary = df.groupby(env_column)[cost_column].sum()
    summary = summary.sort_values(ascending=False)
    total = summary.sum()

    for env, cost in summary.items():
        percentage = (cost / total * 100) if total > 0 else 0
        print(f"{env}: {cost:.2f} USD ({percentage:.1f}%)")

    print(f"Total cost: {total:.2f} USD")

if __name__ == "__main__":
    environment_wise_cost(
        "data/processed/aws_cur.parquet",
        "resourceTags/user:Environment",
        "lineItem/UnblendedCost"
    )
    print("\nEnvironment cost analysis completed")
