# Midterm Revisions — CS251 Integrative BCS Project

## 1. Literature Overview

1. **Nazário et al. (2017)**  
   Nazário, R. T. F., e Silva, J. L., Sobreiro, V. A., & Kimura, H. (2017). A literature review of technical analysis on stock markets. *The Quarterly Review of Economics and Finance*, 66, 115–126. https://doi.org/10.1016/j.qref.2017.01.014  
   This review shows that technical indicators and trend methods vary in effectiveness across markets and timeframes rather than offering guaranteed signals. That supports keeping this project focused on clear historical trend observation for six-month Apple (`AAPL`) data instead of claiming predictive certainty.

2. **Lehoczky & Schervish (2018)**  
   Lehoczky, J., & Schervish, M. (2018). Overview and history of statistics for equity markets. *Annual Review of Statistics and Its Application*, 5, 265–288. https://doi.org/10.1146/annurev-statistics-031017-100518  
   This paper highlights how quantitative and statistical summaries help structure and interpret equity return and price behavior over time. It directly supports computing basic summary statistics—such as averages, dispersion, and percentage changes—on historical `AAPL` data before drawing conclusions.

3. **Ma et al. (2019)**  
   Ma, C., Wen, D., & Jiang, Y. (2019). Further mining the predictability of moving averages: Evidence from the US stock market. *International Journal of Finance & Economics* / Semantic Scholar record: https://www.semanticscholar.org/paper/Further-Mining-the-Predictability-of-Moving-from-US-Ma-Wen/c78bf8050e796aadb66699cd03780bdfffc51a6c  
   This study examines moving averages on US equity data and finds that moving-average behavior relates to short-term return patterns under certain conditions. It motivates computing rolling moving averages in Python to smooth daily `AAPL` price fluctuations and inspect medium-term trends over six months.

## 2. Method & Variables

### Analysis Method
1. Load six months of historical Apple (`AAPL`) stock data from `data/raw/` into a Pandas DataFrame and parse the date column.
2. Run data-quality checks (row count, column data types, and missing values) and compute descriptive statistics (mean, median, min/max, dispersion such as standard deviation, and percentage changes).
3. Calculate rolling moving averages on closing prices to smooth daily noise and visualize price movements and trends using Matplotlib line charts.

### Variables
* **Independent Variable:** Trading date (`Date`) across the six-month observation window, serving as the ordered time index along which price changes are tracked.
* **Dependent / Outcome Variables:** Closing price (`Close`) and derived trend/return metrics—specifically daily/period percentage changes and rolling moving averages—used to measure and visualize how `AAPL` price behavior evolves over time (with `Open`, `High`, `Low`, and `Volume` included as supporting dataset fields).
