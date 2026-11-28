from pathlib import Path
import pandas as pd


def load_stock_data(csv_path: str | Path) -> pd.DataFrame:
    """Load stock CSV data and parse the Date column."""
    df = pd.read_csv(csv_path)
    df["Date"] = pd.to_datetime(df["Date"])
    df = df.sort_values("Date").reset_index(drop=True)
    return df


def run_baseline_checks(df: pd.DataFrame) -> dict[str, float]:
    """Print dataset checks and basic descriptive statistics for Close."""
    print("=== DATASET CHECKS ===")
    print(f"Row count: {len(df)}")
    print(f"Columns: {list(df.columns)}")
    print("\nData types:")
    print(df.dtypes)
    print("\nMissing values:")
    print(df.isnull().sum())

    close_series = pd.to_numeric(df["Close"], errors="coerce")
    q25 = close_series.quantile(0.25)
    q75 = close_series.quantile(0.75)

    stats = {
        "mean": float(close_series.mean()),
        "median": float(close_series.median()),
        "std": float(close_series.std()),
        "iqr": float(q75 - q25),
        "min": float(close_series.min()),
        "max": float(close_series.max()),
    }

    print("\n=== DESCRIPTIVE STATISTICS (CLOSE) ===")
    print(f"Mean:                 {stats['mean']:.2f}")
    print(f"Median:               {stats['median']:.2f}")
    print(f"Std Dev (dispersion): {stats['std']:.2f}")
    print(f"IQR (dispersion):     {stats['iqr']:.2f}")
    print(f"Min:                  {stats['min']:.2f}")
    print(f"Max:                  {stats['max']:.2f}")

    return stats


if __name__ == "__main__":
    data_file = Path("data/raw/aapl_sample.csv")
    stock_df = load_stock_data(data_file)
    run_baseline_checks(stock_df)
