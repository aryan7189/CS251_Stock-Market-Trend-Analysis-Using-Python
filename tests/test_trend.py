from pathlib import Path
from src.trend_analysis import add_trend_features, load_prices, plot_trend, summarize_trends


def test_trend_features_and_chart(tmp_path: Path):
    df = load_prices("data/raw/aapl_sample.csv")
    featured = add_trend_features(df, short_window=2, long_window=3)

    assert "pct_change" in featured.columns
    assert "ma_2" in featured.columns
    assert "ma_3" in featured.columns
    assert featured["ma_3"].notna().sum() == len(df) - 2

    chart_file = plot_trend(featured, output_path=tmp_path / "trend.png", short_window=2, long_window=3)
    assert chart_file.exists()

    summary = summarize_trends(featured)
    assert summary["rows"] == len(df)
