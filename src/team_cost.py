import pandas as pd
import os

def team_wise_cost(file_path, team_column, cost_column):
    """Calculate team-wise cloud cost for FinOps chargeback"""
    if not os.path.exists(file_path):
        print(f"File not found: {file_path}")
        return

    df = pd.read_parquet(file_path)
    print(f"\nTeam-wise Cost: {file_path}")

    if team_column not in df.columns or cost_column not in df.columns:
        print("Required columns not found")
        print(f"Available columns: {list(df.columns)}")
        return

    df[team_column] = df[team_column].fillna("untagged")
    df[team_column] = df[team_column].replace("", "untagged")

    summary = df.groupby(team_column)[cost_column].sum()
    summary = summary.sort_values(ascending=False)
    total = summary.sum()

    for team, cost in summary.items():
        percentage = (cost / total * 100) if total > 0 else 0
        print(f"{team}: {cost:.2f} USD ({percentage:.1f}%)")

    print(f"Total teams: {len(summary)}")
    print(f"Total cost: {total:.2f} USD")

if __name__ == "__main__":
    team_wise_cost(
        "data/processed/aws_cur.parquet",
        "resourceTags/user:Team",
        "lineItem/UnblendedCost"
    )
    print("\nTeam cost analysis completed")
