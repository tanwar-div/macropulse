import numpy as np
import pandas as pd

from macropulse.analysis import event_windows
from macropulse.events import align_to_trading_days


def test_event_windows():
    idx = pd.bdate_range("2023-01-01", periods=60)
    prices = pd.DataFrame({"gold": np.linspace(100, 120, 60)}, index=idx)
    ev = pd.DataFrame({"date": [idx[20]], "type": ["CPI"], "label": ["x"]})
    out = event_windows(prices, align_to_trading_days(ev, idx))
    assert set(out["window"]) == {1, 3, 5}
