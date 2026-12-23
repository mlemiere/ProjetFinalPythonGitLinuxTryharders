"""Tests du snapshot : petites séries faites à la main, aucun appel réseau."""

from datetime import date

import pytest

from src.app import snapshot as snap


def make_rows(ticker, dates, start=100.0):
    return [
        {
            "date": d,
            "ticker": ticker,
            "open": start + i,
            "high": start + i,
            "low": start + i,
            "close": start + i,
            "volume": 1000,
        }
        for i, d in enumerate(dates)
    ]


DATES = ["2026-01-02", "2026-02-02", "2026-03-02", "2026-04-01", "2026-05-01"]


def fake_fetch(symbol, canonical_ticker, period, interval):
    return make_rows(canonical_ticker, DATES)


def failing_fetch(symbol, canonical_ticker, period, interval):
    raise ConnectionError("pas de réseau")


def fake_sample(canonical_ticker):
    return make_rows(canonical_ticker, DATES)


def test_snapshot_from_yahoo():
    s = snap.build_market_snapshot(fetch=fake_fetch, load_sample=fake_sample)
    assert s["ok"] is True
    assert s["source"] == "yahoo"
    assert [a["ticker"] for a in s["assets"]] == ["BLK", "MSFT", "SP500"]
    assert set(s["periods"]) == {"1M", "3M", "6M", "1Y"}


def test_snapshot_falls_back_to_sample_data():
    s = snap.build_market_snapshot(fetch=failing_fetch, load_sample=fake_sample)
    assert s["ok"] is True
    assert s["source"] == "sample"
    assert "LIVE" in s["source_label"]
    assert any("Yahoo Finance indisponible" in m for m in s["messages"])


def test_snapshot_empty_yahoo_falls_back():
    s = snap.build_market_snapshot(fetch=lambda *args: [], load_sample=fake_sample)
    assert s["source"] == "sample"


def test_snapshot_no_data_at_all():
    def broken_sample(ticker):
        raise FileNotFoundError(ticker)

    s = snap.build_market_snapshot(fetch=failing_fetch, load_sample=broken_sample)
    assert s["ok"] is False
    assert s["periods"] == {}
    assert s["messages"]


def test_period_view_contents():
    s = snap.build_market_snapshot(fetch=fake_fetch, load_sample=fake_sample)
    view = s["periods"]["1Y"]
    assert view["start"] == DATES[0]
    assert view["end"] == DATES[-1]
    assert view["n_dates"] == len(DATES)
    assert view["indicators"]["SP500"]["relative_performance"] is None
    assert set(view["indicators"]["BLK"]) == {
        "period_return",
        "relative_performance",
        "volatility",
        "max_drawdown",
    }


def test_filter_period_keeps_last_months():
    rows = make_rows("BLK", DATES)
    assert [r["date"] for r in snap.filter_period(rows, "1M")] == DATES[-2:]
    assert [r["date"] for r in snap.filter_period(rows, "3M")] == DATES[1:]
    assert snap.filter_period(rows, "1Y") == rows
    assert snap.filter_period([], "1M") == []


@pytest.mark.parametrize(
    ("day", "months", "expected"),
    [
        (date(2026, 5, 15), 1, date(2026, 4, 15)),
        (date(2026, 3, 31), 1, date(2026, 2, 28)),
        (date(2026, 1, 10), 3, date(2025, 10, 10)),
    ],
)
def test_months_before(day, months, expected):
    assert snap.months_before(day, months) == expected
