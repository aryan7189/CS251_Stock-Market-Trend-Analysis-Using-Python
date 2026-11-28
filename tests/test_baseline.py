from pathlib import Path
from src.baseline_analysis import load_stock_data, run_baseline_checks


def test_baseline_pipeline():
    csv_path = Path("data/raw/aapl_sample.csv")
    assert csv_path.exists(), "Expected data/raw/aapl_sample.csv to exist"
    df = load_stock_data(csv_path)
    assert not df.empty, "Dataset should not be empty"
    stats = run_baseline_checks(df)
    assert stats["max"] >= stats["min"]
