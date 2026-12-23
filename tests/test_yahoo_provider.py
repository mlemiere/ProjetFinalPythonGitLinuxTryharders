import math

import pandas as pd
import pytest

from src.data import yahoo_provider

COLUMNS = ["Open", "High", "Low", "Close", "Volume"]


def use_fake_yahoo(monkeypatch, history):
    """Replace yf.Ticker so that the tests never use the internet."""
    calls = []

    class FakeTicker:
        def __init__(self, symbol):
            self.symbol = symbol

        def history(self, **options):
            calls.append({"symbol": self.symbol, **options})
            return history

    monkeypatch.setattr(yahoo_provider.yf, "Ticker", FakeTicker)
    return calls


def make_history(closes, volumes):
    dates = pd.date_range("2026-01-05", periods=len(closes), freq="D")
    rows = [[1.0, 2.0, 0.5, close, vol] for close, vol in zip(closes, volumes)]
    return pd.DataFrame(rows, index=dates, columns=COLUMNS)


def test_rows_follow_the_contract(monkeypatch):
    use_fake_yahoo(monkeypatch, make_history([1.5], [100]))
    rows = yahoo_provider.fetch_yahoo_prices("^GSPC", "SP500")
    assert rows == [
        {
            "date": "2026-01-05",
            "ticker": "SP500",
            "open": 1.0,
            "high": 2.0,
            "low": 0.5,
            "close": 1.5,
            "volume": 100,
        }
    ]


def test_yahoo_is_called_with_the_right_options(monkeypatch):
    calls = use_fake_yahoo(monkeypatch, make_history([1.5], [100]))
    yahoo_provider.fetch_yahoo_prices("^GSPC", "SP500", "6mo", "1d")
    assert calls == [
        {"symbol": "^GSPC", "period": "6mo", "interval": "1d", "auto_adjust": True}
    ]


def test_missing_prices_are_cleaned(monkeypatch):
    history = make_history([1.5, math.nan], [100, math.nan])
    use_fake_yahoo(monkeypatch, history)
    rows = yahoo_provider.fetch_yahoo_prices("BLK", "BLK")
    assert len(rows) == 1
    assert rows[0]["date"] == "2026-01-05"


def test_empty_answer_raises_an_error(monkeypatch):
    use_fake_yahoo(monkeypatch, make_history([], []))
    with pytest.raises(ValueError):
        yahoo_provider.fetch_yahoo_prices("BLK", "BLK")


def test_only_invalid_prices_raises_an_error(monkeypatch):
    use_fake_yahoo(monkeypatch, make_history([math.nan], [0]))
    with pytest.raises(ValueError):
        yahoo_provider.fetch_yahoo_prices("BLK", "BLK")
