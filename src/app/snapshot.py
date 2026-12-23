"""Snapshot du marché : tout ce que le dashboard affiche, déjà calculé.

build_market_snapshot() récupère les 3 séries (Yahoo Finance, ou les données
d'exemple en secours), garde les dates communes, puis appelle les calculs de
src/analytics/comparison.py pour chaque période proposée dans le dashboard.
Le dashboard ne fait que lire ce dictionnaire.
"""

from datetime import date

from src import config
from src.analytics import comparison
from src.data.sample_provider import load_sample_prices
from src.data.yahoo_provider import fetch_yahoo_prices

# Clé de période -> (libellé, nombre de mois ; None = tout l'historique)
PERIODS = {
    "1M": ("1 mois", 1),
    "3M": ("3 mois", 3),
    "6M": ("6 mois", 6),
    "1Y": ("1 an", None),
}
DEFAULT_PERIOD = "1Y"

SOURCE_LABELS = {
    "yahoo": "Yahoo Finance (yfinance), prix ajustés",
    "sample": "Données d'exemple hors ligne (data/sample), pas des données LIVE",
}


def assets():
    """Instrument A, instrument B puis l'indice, avec leur rôle."""
    return [
        {**config.INSTRUMENT_A, "role": "Instrument A"},
        {**config.INSTRUMENT_B, "role": "Instrument B"},
        {**config.BENCHMARK, "role": "Indice de référence"},
    ]


def load_all_prices(fetch=fetch_yahoo_prices, load_sample=load_sample_prices):
    """Charge les 3 séries. Bascule sur les données d'exemple si Yahoo échoue.

    Renvoie (prix par ticker, source, messages).
    """
    try:
        prices = {
            a["ticker"]: fetch(
                a["yahoo_symbol"], a["ticker"], config.PERIOD, config.INTERVAL
            )
            for a in assets()
        }
        if all(prices.values()):
            return prices, "yahoo", []
        problem = "Yahoo Finance n'a renvoyé aucune donnée pour au moins une série"
    except Exception as exc:  # noqa: BLE001 - toute erreur réseau ou Yahoo
        problem = f"Yahoo Finance indisponible ({exc})"

    try:
        prices = {a["ticker"]: load_sample(a["ticker"]) for a in assets()}
    except Exception as exc:  # noqa: BLE001
        return {}, "none", [f"{problem}. Données d'exemple illisibles ({exc})."]
    return prices, "sample", [f"{problem} : affichage des données d'exemple."]


def months_before(day, months):
    """Même jour, `months` mois plus tôt (borné à la fin du mois)."""
    year, month = divmod(day.year * 12 + day.month - 1 - months, 12)
    month += 1
    for d in (day.day, 30, 29, 28):
        try:
            return date(year, month, d)
        except ValueError:
            continue
    raise ValueError(day)


def filter_period(rows, period):
    """Garde les lignes de la période choisie (fin = dernière date)."""
    months = PERIODS[period][1]
    if months is None or not rows:
        return rows
    last = date.fromisoformat(max(r["date"] for r in rows))
    start = months_before(last, months).isoformat()
    return [r for r in rows if r["date"] >= start]


def period_view(series, period):
    """Base 100 et indicateurs d'une période. `series` : ticker -> lignes."""
    window = {t: filter_period(rows, period) for t, rows in series.items()}
    dates = sorted({r["date"] for rows in window.values() for r in rows})
    benchmark = config.BENCHMARK["ticker"]
    returns = {t: comparison.calculate_period_return(r) for t, r in window.items()}

    indicators = {}
    for ticker, rows in window.items():
        indicators[ticker] = {
            "period_return": returns[ticker],
            "relative_performance": (
                None
                if ticker == benchmark
                else comparison.calculate_relative_performance(
                    returns[ticker], returns[benchmark]
                )
            ),
            "volatility": comparison.calculate_volatility(rows),
            "max_drawdown": comparison.calculate_max_drawdown(rows),
        }
    return {
        "label": PERIODS[period][0],
        "start": dates[0] if dates else None,
        "end": dates[-1] if dates else None,
        "n_dates": len(dates),
        "base_100": [
            p for rows in window.values() for p in comparison.calculate_base_100(rows)
        ],
        "indicators": indicators,
    }


def build_market_snapshot(fetch=fetch_yahoo_prices, load_sample=load_sample_prices):
    """Construit le snapshot lu par le dashboard.

    `fetch` et `load_sample` sont remplaçables pour les tests (pas de réseau).
    """
    snapshot = {
        "assets": assets(),
        "lookback_label": config.LOOKBACK_LABEL,
        "interval_label": config.INTERVAL_LABEL,
        "source": "none",
        "source_label": "Aucune donnée",
        "messages": [],
        "periods": {},
        "default_period": DEFAULT_PERIOD,
        "ok": False,
    }
    prices, source, messages = load_all_prices(fetch, load_sample)
    snapshot["source"] = source
    snapshot["source_label"] = SOURCE_LABELS.get(source, "Aucune donnée")
    snapshot["messages"] = messages

    tickers = [a["ticker"] for a in assets()]
    missing = [t for t in tickers if not prices.get(t)]
    if missing:
        snapshot["messages"].append(
            "Données indisponibles pour : " + ", ".join(missing) + "."
        )
        return snapshot

    aligned = dict(zip(tickers, comparison.align_series(*(prices[t] for t in tickers))))
    all_dates = {r["date"] for t in tickers for r in prices[t]}
    common = {r["date"] for r in aligned[tickers[0]]}
    if not common:
        snapshot["messages"].append("Aucune date commune aux 3 séries.")
        return snapshot
    dropped = len(all_dates - common)
    if dropped:
        snapshot["messages"].append(
            f"{dropped} date(s) absente(s) d'au moins une série : exclues des calculs."
        )

    snapshot["periods"] = {p: period_view(aligned, p) for p in PERIODS}
    snapshot["ok"] = True
    return snapshot
