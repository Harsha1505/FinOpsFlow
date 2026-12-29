import pandas as pd
import os

def daily_cost_trend(file_path, date_column, cost_column):
    """Calculate daily cloud cost trend from billing data"""
    if not os.path.exists(file_path):
        print(f"File not found: {file_path}")
        return

    df = pd.read_parquet(file_path)
    print(f"\nDaily Cost Trend: {file_path}")

    if date_column not in df.columns or cost_column not in df.columns:
        print("Required columns not found")
        print(f"Available columns: {list(df.columns)}")
        return

    df[date_column] = pd.to_datetime(df[date_column], errors="coerce")
    df = df.dropna(subset=[date_column])
    df["usage_date"] = df[date_column].dt.date

    trend = df.groupby("usage_date")[cost_column].sum()
    trend = trend.sort_index()

    for date, cost in trend.items():
        print(f"{date}: {cost:.2f} USD")

    print(f"Total days tracked: {len(trend)}")

if __name__ == "__main__":
    daily_cost_trend(
        "data/processed/aws_cur.parquet",
        "lineItem/UsageStartDate",
        "lineItem/UnblendedCost"
    )
    print("\nDaily cost trend completed")
