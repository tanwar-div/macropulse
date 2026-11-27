import pandas as pd

WINDOWS = (1, 3, 5)


def event_windows(prices: pd.DataFrame, events: pd.DataFrame, windows=WINDOWS) -> pd.DataFrame:
    """Pct change and realized vol of each asset over N days after each event."""
    rets = prices.pct_change()
    rows = []
    for _, ev in events.iterrows():
        i = prices.index.get_loc(ev["trading_day"])
        for n in windows:
            if i + n >= len(prices):
                continue
            chg = prices.iloc[i + n] / prices.iloc[i - 1] - 1
            vol = rets.iloc[i : i + n + 1].std()
            for asset in prices.columns:
                rows.append(
                    {"type": ev["type"], "label": ev["label"], "date": ev["trading_day"],
                     "window": n, "asset": asset, "change": chg[asset], "vol": vol[asset]}
                )
    return pd.DataFrame(rows)


def rolling_correlation(prices: pd.DataFrame, a: str, b: str, window: int = 60) -> pd.Series:
    r = prices.pct_change()
    return r[a].rolling(window).corr(r[b])


def volatility_regime(series: pd.Series, window: int = 20) -> pd.Series:
    """Label 'high' when rolling vol is above its median, else 'low'."""
    vol = series.pct_change().rolling(window).std()
    return (vol > vol.median()).map({True: "high", False: "low"})
