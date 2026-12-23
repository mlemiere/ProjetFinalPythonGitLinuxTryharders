"""Dashboard Dash de MarketPulse.

Il lit uniquement le snapshot (src/app/snapshot.py) : il ne télécharge rien et
ne calcule rien. Lancement : python -m src.app.dashboard
"""

import plotly.graph_objects as go
from dash import Dash, Input, Output, dcc, html

from src.app.snapshot import build_market_snapshot

COLORS = {"Instrument A": "#d1495b", "Instrument B": "#2e86ab"}
BENCHMARK_COLOR = "#1f3a5f"

CARD_STYLE = {
    "flex": "1",
    "minWidth": "220px",
    "padding": "14px",
    "border": "1px solid #ddd",
    "borderRadius": "8px",
    "background": "#fafafa",
}
ALERT_STYLE = {
    "padding": "10px 14px",
    "margin": "8px 0",
    "borderRadius": "6px",
    "background": "#fff4e5",
    "border": "1px solid #f0a020",
}


def format_pct(value, signed=False, unit="%"):
    """6.48 -> '6,48 %' (les calculs renvoient déjà des pourcentages)."""
    if value is None:
        return "n/d"
    text = f"{value:+.2f}" if signed else f"{value:.2f}"
    return f"{text.replace('.', ',')} {unit}"


def asset_label(asset):
    return f"{asset['name']} ({asset['ticker']})"


def build_figure(snapshot, period):
    """Les 3 courbes en base 100 pour la période choisie."""
    fig = go.Figure()
    view = snapshot["periods"].get(period)
    if not view or view["n_dates"] < 2:
        fig.add_annotation(
            text="Pas de données à afficher",
            showarrow=False,
            x=0.5,
            y=0.5,
            xref="paper",
            yref="paper",
        )
        return fig

    for asset in snapshot["assets"]:
        points = [p for p in view["base_100"] if p["ticker"] == asset["ticker"]]
        is_benchmark = asset["role"] == "Indice de référence"
        fig.add_trace(
            go.Scatter(
                x=[p["date"] for p in points],
                y=[p["value"] for p in points],
                mode="lines",
                name=asset_label(asset),
                line={
                    "color": COLORS.get(asset["role"], BENCHMARK_COLOR),
                    "width": 3 if is_benchmark else 2,
                    "dash": "dash" if is_benchmark else "solid",
                },
            )
        )
    fig.add_hline(y=100, line_dash="dot", line_color="grey")
    fig.update_layout(
        yaxis_title="Base 100 au premier jour de la période",
        xaxis_title="Date",
        hovermode="x unified",
        template="plotly_white",
        legend={"orientation": "h", "y": -0.2},
        margin={"l": 40, "r": 20, "t": 20, "b": 40},
    )
    return fig


def kpi_cards(snapshot, period):
    """Une carte d'indicateurs par actif."""
    view = snapshot["periods"].get(period)
    cards = []
    for asset in snapshot["assets"]:
        values = view["indicators"].get(asset["ticker"], {}) if view else {}
        rows = [
            ("Performance", format_pct(values.get("period_return"), signed=True)),
            (
                "Écart face à l'indice",
                format_pct(values.get("relative_performance"), True, "pts"),
            ),
            ("Volatilité annualisée", format_pct(values.get("volatility"))),
            ("Drawdown maximal", format_pct(values.get("max_drawdown"))),
        ]
        if asset["role"] == "Indice de référence":
            rows.pop(1)
        cards.append(
            html.Div(
                className="kpi-card",
                style=CARD_STYLE,
                children=[
                    html.Div(
                        asset["role"], style={"fontSize": "0.8em", "color": "#666"}
                    ),
                    html.H3(asset_label(asset), style={"margin": "4px 0 10px"}),
                    html.Table(
                        [
                            html.Tr(
                                [
                                    html.Td(label, style={"paddingRight": "12px"}),
                                    html.Td(value, style={"fontWeight": "bold"}),
                                ]
                            )
                            for label, value in rows
                        ]
                    ),
                ],
            )
        )
    return cards


def period_text(snapshot, period):
    view = snapshot["periods"].get(period)
    frequency = f"Fréquence : {snapshot['interval_label']}"
    if not view or not view["start"]:
        return f"Période : n/d · {frequency}"
    return (
        f"Période : du {view['start']} au {view['end']} "
        f"({view['n_dates']} séances communes) · {frequency} · "
        "Unités : base 100, indicateurs en %"
    )


def alerts(snapshot):
    messages = list(snapshot["messages"])
    if snapshot["source"] == "sample":
        messages.insert(
            0, "Données d'exemple (hors ligne) : ce ne sont pas des données LIVE."
        )
    if not snapshot["ok"] and not messages:
        messages.append("Données indisponibles.")
    return [html.Div(m, className="alert", style=ALERT_STYLE) for m in messages]


def create_app(snapshot=None):
    """Crée l'application. `snapshot` peut être fourni (tests, sans réseau)."""
    if snapshot is None:
        snapshot = build_market_snapshot()
    a, b, benchmark = snapshot["assets"]
    period_options = [
        {"label": view["label"], "value": key}
        for key, view in snapshot["periods"].items()
    ]

    app = Dash(__name__, title="MarketPulse")
    app.layout = html.Div(
        style={"fontFamily": "sans-serif", "maxWidth": "1100px", "margin": "auto"},
        children=[
            html.H1("MarketPulse"),
            html.H2(
                f"{asset_label(a)} et {asset_label(b)} "
                f"face au {asset_label(benchmark)}",
                style={"fontWeight": "normal"},
            ),
            html.Div(f"Source : {snapshot['source_label']}", style={"color": "#444"}),
            html.Div(id="period-info", style={"color": "#444"}),
            html.Div(alerts(snapshot), id="alerts"),
            html.Div(
                [
                    html.Label("Période affichée : "),
                    dcc.RadioItems(
                        id="period",
                        options=period_options,
                        value=snapshot["default_period"],
                        inline=True,
                    ),
                ],
                style={"margin": "16px 0"},
            ),
            html.Div(
                id="kpis",
                style={"display": "flex", "gap": "12px", "flexWrap": "wrap"},
            ),
            dcc.Graph(id="chart"),
        ],
    )

    @app.callback(
        Output("chart", "figure"),
        Output("kpis", "children"),
        Output("period-info", "children"),
        Input("period", "value"),
    )
    def update(period):
        return (
            build_figure(snapshot, period),
            kpi_cards(snapshot, period),
            period_text(snapshot, period),
        )

    return app


if __name__ == "__main__":
    app = create_app()
    app.run(debug=False)
