import pandas as pd


def load_events(path: str = "data/events.csv") -> pd.DataFrame:
    return pd.read_csv(path, parse_dates=["date"])


def align_to_trading_days(events: pd.DataFrame, index: pd.DatetimeIndex) -> pd.DataFrame:
    """Snap each event date to the next available trading day."""
    pos = index.searchsorted(events["date"])
    keep = pos < len(index)
    out = events[keep].copy()
    out["trading_day"] = index[pos[keep]]
    return out
