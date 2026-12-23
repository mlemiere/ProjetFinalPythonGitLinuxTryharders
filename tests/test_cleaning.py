import math

from src.data.cleaning import clean_prices


def make_row(date, close):
    return {
        "date": date,
        "ticker": "MSFT",
        "open": 1.0,
        "high": 1.0,
        "low": 1.0,
        "close": close,
        "volume": 100,
    }


def test_rows_are_sorted_by_date():
    rows = [make_row("2026-01-03", 3.0), make_row("2026-01-01", 1.0)]
    cleaned = clean_prices(rows)
    assert cleaned[0]["date"] == "2026-01-01"
    assert cleaned[1]["date"] == "2026-01-03"


def test_duplicate_dates_are_removed():
    rows = [make_row("2026-01-01", 1.0), make_row("2026-01-01", 2.0)]
    cleaned = clean_prices(rows)
    assert len(cleaned) == 1
    assert cleaned[0]["close"] == 1.0


def test_missing_close_is_removed():
    rows = [
        make_row("2026-01-01", None),
        make_row("2026-01-02", math.nan),
        make_row("2026-01-03", 5.0),
    ]
    cleaned = clean_prices(rows)
    assert len(cleaned) == 1
    assert cleaned[0]["date"] == "2026-01-03"


def test_zero_or_negative_close_is_removed():
    rows = [make_row("2026-01-01", 0.0), make_row("2026-01-02", -4.0)]
    cleaned = clean_prices(rows)
    assert cleaned == []
