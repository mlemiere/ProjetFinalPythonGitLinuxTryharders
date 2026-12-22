"""Tests du dashboard : il lit un snapshot fait à la main, sans réseau."""

from dash import Dash

from src.app import dashboard

ASSETS = [
    {"ticker": "BLK", "name": "BlackRock", "role": "Instrument A"},
    {"ticker": "MSFT", "name": "Microsoft", "role": "Instrument B"},
    {"ticker": "SP500", "name": "S&P 500", "role": "Indice de référence"},
]


def make_snapshot(source="yahoo", ok=True):
    dates = ["2026-01-02", "2026-01-05", "2026-01-06"]
    base_100 = [
        {"date": d, "ticker": a["ticker"], "value": 100.0 + i}
        for a in ASSETS
        for i, d in enumerate(dates)
    ]
    indicators = {
        a["ticker"]: {
            "period_return": 6.48,
            "relative_performance": None if a["ticker"] == "SP500" else 1.5,
            "volatility": 20.0,
            "max_drawdown": -8.25,
        }
        for a in ASSETS
    }
    view = {
        "label": "1 an",
        "start": dates[0],
        "end": dates[-1],
        "n_dates": len(dates),
        "base_100": base_100,
        "indicators": indicators,
    }
    return {
        "assets": ASSETS,
        "lookback_label": "1 year",
        "interval_label": "Daily",
        "source": source,
        "source_label": "test",
        "messages": [],
        "periods": {"1Y": view} if ok else {},
        "default_period": "1Y",
        "ok": ok,
    }


def test_create_app():
    app = dashboard.create_app(make_snapshot())
    assert isinstance(app, Dash)
    layout = str(app.layout)
    assert "BlackRock (BLK)" in layout
    assert "S&P 500 (SP500)" in layout


def test_figure_has_three_curves_in_base_100():
    fig = dashboard.build_figure(make_snapshot(), "1Y")
    assert len(fig.data) == 3
    assert all(trace.y[0] == 100.0 for trace in fig.data)


def test_figure_without_data():
    fig = dashboard.build_figure(make_snapshot(ok=False), "1Y")
    assert len(fig.data) == 0
    assert fig.layout.annotations


def test_kpi_cards():
    cards = dashboard.kpi_cards(make_snapshot(), "1Y")
    assert len(cards) == 3
    text = str(cards)
    assert "+6,48 %" in text
    assert "+1,50 pts" in text
    assert "-8,25 %" in text


def test_sample_data_is_flagged():
    text = str(dashboard.alerts(make_snapshot(source="sample")))
    assert "exemple" in text and "LIVE" in text


def test_missing_data_message():
    snapshot = make_snapshot(source="none", ok=False)
    assert "indisponibles" in str(dashboard.alerts(snapshot))
    assert "n/d" in dashboard.period_text(snapshot, "1Y")


def test_no_alert_when_data_is_fine():
    assert dashboard.alerts(make_snapshot()) == []


def test_format_pct():
    assert dashboard.format_pct(6.48) == "6,48 %"
    assert dashboard.format_pct(1.5, signed=True, unit="pts") == "+1,50 pts"
    assert dashboard.format_pct(None) == "n/d"
