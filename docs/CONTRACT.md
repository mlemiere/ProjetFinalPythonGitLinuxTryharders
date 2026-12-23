# Contrat MarketPulse

## Ligne canonique

Toutes les fonctions échangent des listes de dictionnaires :

```text
{"date": "YYYY-MM-DD", "ticker": "BLK", "open": 0.0, "high": 0.0,
 "low": 0.0, "close": 0.0, "volume": 0}
```

Le ticker est toujours le ticker canonique (BLK, MSFT, SP500).
Le symbole Yahoo (^GSPC) reste dans src/data.

## Fonctions

| Fichier | Fonction | Responsable |
|---|---|---|
| src/config.py | INSTRUMENT_A, INSTRUMENT_B, BENCHMARK, PERIOD, INTERVAL | Jeanne |
| src/data/sample_provider.py | load_sample_prices(canonical_ticker) | Jeanne |
| src/data/yahoo_provider.py | fetch_yahoo_prices(symbol, canonical_ticker, period, interval) | Esther |
| src/analytics/comparison.py | align_series, calculate_period_return, calculate_daily_returns, calculate_base_100, calculate_relative_performance, calculate_volatility, calculate_max_drawdown | Maelys |
| src/app/snapshot.py | build_market_snapshot() | Léopold |
| src/app/dashboard.py | application Dash, lit uniquement le snapshot | Léopold |

## Unités

- Rendements, volatilité, drawdown : nombres en pourcentage (6.48 = +6.48 %)
- Performance relative : instrument moins indice, en points de pourcentage
- Base 100 : liste de {"date", "ticker", "value"}, la première valeur vaut 100

## Règles

- Le dashboard ne télécharge rien et ne calcule rien : il lit le snapshot.
- Les calculs ne contiennent aucun ticker ni symbole Yahoo.
- Les tests n'appellent jamais Yahoo Finance.