from pathlib import Path
import matplotlib.pyplot as plt
import pandas as pd


def load_prices(csv_path: str | Path) -> pd.DataFrame:
    """Load AAPL CSV data sorted chronologically by Date."""
    df = pd.read_csv(csv_path)
    df["Date"] = pd.to_datetime(df["Date"])
    df = df.sort_values("Date").reset_index(drop=True)
    df["Close"] = pd.to_numeric(df["Close"], errors="coerce")
    return df


def add_trend_features(
    df: pd.DataFrame,
    short_window: int = 2,
    long_window: int = 3,
) -> pd.DataFrame:
    """Add percentage returns and rolling moving averages on Close."""
    out = df.copy()
    out["pct_change"] = out["Close"].pct_change() * 100
    out[f"ma_{short_window}"] = out["Close"].rolling(window=short_window).mean()
    out[f"ma_{long_window}"] = out["Close"].rolling(window=long_window).mean()
    return out


def plot_trend(
    df: pd.DataFrame,
    output_path: str | Path = "outputs/aapl_trend.png",
    short_window: int = 2,
    long_window: int = 3,
) -> Path:
    """Save a Matplotlib line chart of Close price and moving averages."""
    out_file = Path(output_path)
    out_file.parent.mkdir(parents=True, exist_ok=True)

    fig, ax = plt.subplots(figsize=(9, 5))
    ax.plot(df["Date"], df["Close"], marker="o", label="Close")
    ax.plot(
        df["Date"],
        df[f"ma_{short_window}"],
        marker="s",
        linestyle="--",
        label=f"{short_window}-Period MA",
    )
    ax.plot(
        df["Date"],
        df[f"ma_{long_window}"],
        marker="^",
        linestyle="-.",
        label=f"{long_window}-Period MA",
    )

    ax.set_title("AAPL Historical Closing Price & Rolling Moving Averages")
    ax.set_xlabel("Date")
    ax.set_ylabel("Price (USD)")
    ax.legend()
    ax.grid(True, alpha=0.3)
    fig.tight_layout()
    fig.savefig(out_file, dpi=150)
    plt.close(fig)
    return out_file


def summarize_trends(df: pd.DataFrame) -> dict[str, float]:
    """Return key descriptive and return metrics."""
    returns = df["pct_change"].dropna()
    return {
        "rows": float(len(df)),
        "close_mean": float(df["Close"].mean()),
        "close_median": float(df["Close"].median()),
        "close_std": float(df["Close"].std()),
        "avg_pct_change": float(returns.mean()) if not returns.empty else 0.0,
        "cumulative_pct_change": float(
            ((df["Close"].iloc[-1] - df["Close"].iloc[0]) / df["Close"].iloc[0]) * 100
        ),
    }


if __name__ == "__main__":
    raw_df = load_prices("data/raw/aapl_sample.csv")
    featured_df = add_trend_features(raw_df, short_window=2, long_window=3)
    chart_path = plot_trend(featured_df, short_window=2, long_window=3)
    summary = summarize_trends(featured_df)

    print("=== TREND SUMMARY ===")
    for key, value in summary.items():
        print(f"{key}: {value:.2f}")
    print(f"Chart saved to: {chart_path}")
