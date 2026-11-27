import streamlit as st

from macropulse.analysis import event_windows, rolling_correlation, volatility_regime
from macropulse.events import align_to_trading_days, load_events
from macropulse.ingest import load_market_data
from macropulse.report import summarize

st.title("macropulse")


@st.cache_data
def load():
    prices = load_market_data()
    return prices, align_to_trading_days(load_events(), prices.index)


prices, events = load()

st.subheader("Yield curve (10Y vs short rate)")
st.line_chart(prices[["us10y", "us2y"]])

st.subheader("Rolling correlation: gold vs USD")
st.line_chart(rolling_correlation(prices, "gold", "usd"))

st.subheader("Volatility regime (S&P 500)")
st.bar_chart(volatility_regime(prices["spx"]).value_counts())

st.subheader("Event comparison")
st.dataframe(summarize(event_windows(prices, events)))
