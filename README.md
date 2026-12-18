# Stock Market Trend Analysis Using Python (CS251)

This project analyzes six months of historical Apple Inc. (`AAPL`) stock data using Python, Pandas, and Matplotlib to compute descriptive statistics and visualize general price trends.

## Project Structure
- `docs/midterm_revisions.md` — Literature overview, methodology, and variables
- `data/raw/` — Historical `AAPL` stock dataset (CSV)
- `src/` — Python analysis scripts
- `tests/` — Validation and test scripts

## Setup & How to Run
1. Clone the repository:
   ```bash
   git clone <your-github-repo-url>
   cd <your-repo-folder-name>

   pip install -r requirements.txt

   python src/baseline_analysis.py

python src/trend_analysis.py

## Key Findings (Jan–Jun 2020 Monthly Slice)

Based on the 6-month historical Apple (AAPL) slice in `data/raw/aapl_sample.csv` (`2020-01-01` to `2020-06-01`):

* **Descriptive Statistics (`Close`):** Mean **$75.57**, Median **$75.41**, Standard Deviation **$9.63** (Min: **$63.57** in March 2020; Max: **$91.20** in June 2020).
* **Trend & Volatility:** Closing price dropped sharply during February–March 2020 before rebounding strongly through Q2 2020, resulting in a cumulative period increase from **$77.38** to **$91.20** (**+17.86%**).
* **Moving Averages:** Because the slice contains 6 monthly observations, **2-period** and **3-period** rolling moving averages are used to smooth short-term swings instead of standard daily windows (e.g., 20-day / 50-day).

## Visualization

![AAPL Closing Price and Rolling Moving Averages](outputs/aapl_trend.png)

## Limitations & Future Work

* **Sample granularity:** This analysis uses 6 monthly closing points (`2020-01-01` to `2020-06-01`), which limits statistical power and prevents daily volatility or 20/50-day moving average analysis.
* **Future expansion:** Swapping in a full daily 6-month dataset (~125 trading days) would allow standard technical windows (MA-20, MA-50) and richer return distribution tests.
