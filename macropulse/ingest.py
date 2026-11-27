import pandas as pd

TICKERS = {
    "us10y": "^TNX",
    "us2y": "^IRX",  # 13-week proxy; swap for a 2Y source
    "usd": "DX-Y.NYB",
    "gold": "GC=F",
    "spx": "^GSPC",
    "nifty": "^NSEI",
}


def load_market_data(years: int = 8) -> pd.DataFrame:
    """Daily close prices for all TICKERS, one column per asset."""
    import yfinance as yf

    df = yf.download(list(TICKERS.values()), period=f"{years}y", auto_adjust=True, progress=False)["Close"]
    df = df.rename(columns={v: k for k, v in TICKERS.items()})
    return df.sort_index().ffill().dropna(how="all")
