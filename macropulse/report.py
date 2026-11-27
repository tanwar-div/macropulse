import pandas as pd


def summarize(windows: pd.DataFrame) -> pd.DataFrame:
    """Mean change and vol per event type, asset and window."""
    return (
        windows.groupby(["type", "asset", "window"])[["change", "vol"]]
        .agg(["mean", "std", "count"])
        .round(4)
    )
