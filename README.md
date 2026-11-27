# macropulse

Barebones event-driven macroeconomic analysis platform.

- Events: Fed rate decisions, US CPI releases, employment reports
- Assets: Treasury yields, USD index, gold, equity indices
- Analysis: price change and volatility over 1, 3 and 5-day windows after each event
- Dashboard: yield curve, rolling correlations, volatility regimes, event comparison

## Layout

```
macropulse/
  ingest.py     # download and normalize market data
  events.py     # load events and align them to trading days
  analysis.py   # event-window stats, rolling correlation, vol regimes
  report.py     # summary table
dashboard.py    # Streamlit app
main.py         # CLI report
data/events.csv # event calendar (date,type,label) - fill in
```

## Run

```bash
pip install -r requirements.txt
python main.py
streamlit run dashboard.py
```
