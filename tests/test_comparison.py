import pytest

from src.analytics.comparison import (
    align_series,
    calculate_base_100,
    calculate_daily_returns,
    calculate_period_return,
)


def make_rows(ticker, closes_by_date):
    """Build a small series by hand, in the canonical row format."""
    return [
        {
            "date": day,
            "ticker": ticker,
            "open": close,
            "high": close,
            "low": close,
            "close": close,
            "volume": 0,
        }
        for day, close in closes_by_date
    ]


#  align_series


def test_align_series_keeps_only_common_dates():
    a = make_rows("BLK", [("2026-01-02", 10.0), ("2026-01-05", 11.0)])
    b = make_rows("MSFT", [("2026-01-02", 20.0), ("2026-01-06", 22.0)])
    bench = make_rows(
        "SP500", [("2026-01-02", 100.0), ("2026-01-05", 101.0), ("2026-01-06", 102.0)]
    )

    aligned_a, aligned_b, aligned_bench = align_series(a, b, bench)

    assert [r["date"] for r in aligned_a] == ["2026-01-02"]
    assert [r["date"] for r in aligned_b] == ["2026-01-02"]
    assert [r["date"] for r in aligned_bench] == ["2026-01-02"]


def test_align_series_sorts_dates_and_keeps_the_order_of_the_series():
    a = make_rows("BLK", [("2026-01-05", 11.0), ("2026-01-02", 10.0)])
    b = make_rows("MSFT", [("2026-01-02", 20.0), ("2026-01-05", 21.0)])
    bench = make_rows("SP500", [("2026-01-05", 101.0), ("2026-01-02", 100.0)])

    aligned_a, aligned_b, aligned_bench = align_series(a, b, bench)

    assert [r["date"] for r in aligned_a] == ["2026-01-02", "2026-01-05"]
    assert aligned_a[0]["ticker"] == "BLK"
    assert aligned_b[0]["ticker"] == "MSFT"
    assert aligned_bench[0]["ticker"] == "SP500"


def test_align_series_without_common_dates_returns_empty_lists():
    a = make_rows("BLK", [("2026-01-02", 10.0)])
    b = make_rows("MSFT", [("2026-01-05", 20.0)])
    bench = make_rows("SP500", [("2026-01-06", 100.0)])

    assert align_series(a, b, bench) == ([], [], [])


#  calculate_period_return


def test_calculate_period_return_known_value():
    prices = make_rows("BLK", [("2026-01-02", 200.0), ("2026-01-05", 250.0)])
    assert calculate_period_return(prices) == pytest.approx(25.0)


def test_calculate_period_return_empty_raises():
    with pytest.raises(ValueError):
        calculate_period_return([])


#  calculate_daily_returns


def test_calculate_daily_returns_known_values():
    prices = make_rows(
        "BLK", [("2026-01-02", 100.0), ("2026-01-05", 110.0), ("2026-01-06", 99.0)]
    )

    returns = calculate_daily_returns(prices)

    assert [r["date"] for r in returns] == ["2026-01-05", "2026-01-06"]
    assert [r["value"] for r in returns] == pytest.approx([10.0, -10.0])


#  calculate_base_100


def test_calculate_base_100_starts_at_100():
    prices = make_rows("SP500", [("2026-01-02", 5000.0), ("2026-01-05", 5100.0)])

    base = calculate_base_100(prices)

    assert base[0] == {"date": "2026-01-02", "ticker": "SP500", "value": 100.0}
    assert base[1]["value"] == pytest.approx(102.0)
