from macropulse.analysis import event_windows
from macropulse.events import align_to_trading_days, load_events
from macropulse.ingest import load_market_data
from macropulse.report import summarize


def main():
    prices = load_market_data()
    events = align_to_trading_days(load_events(), prices.index)
    print(summarize(event_windows(prices, events)))


if __name__ == "__main__":
    main()
