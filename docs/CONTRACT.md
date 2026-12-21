\# Contrat MarketPulse



\## Ligne canonique



Toutes les fonctions échangent des listes de dictionnaires :



{"date": "YYYY-MM-DD", "ticker": "BLK", "open": 0.0, "high": 0.0,

&#x20;"low": 0.0, "close": 0.0, "volume": 0}



Le ticker est toujours le ticker canonique (BLK, MSFT, SP500).

Le symbole Yahoo (^GSPC) reste dans src/data.



\## Fonctions



| Fichier | Fonction | Responsable |

|---|---|---|

| src/config.py | INSTRUMENT\_A, INSTRUMENT\_B, BENCHMARK, PERIOD, INTERVAL | Jeanne |

| src/data/sample\_provider.py | load\_sample\_prices(canonical\_ticker) | Jeanne |

| src/data/yahoo\_provider.py | fetch\_yahoo\_prices(symbol, canonical\_ticker, period, interval) | Esther |

| src/analytics/comparison.py | align\_series, calculate\_period\_return, calculate\_daily\_returns, calculate\_base\_100, calculate\_relative\_performance, calculate\_volatility, calculate\_max\_drawdown | Maelys |

| src/app/snapshot.py | build\_market\_snapshot() | Léopold |

| src/app/dashboard.py | application Dash, lit uniquement le snapshot | Léopold |



\## Unités



\- Rendements, volatilité, drawdown : nombres en pourcentage (6.48 = +6.48 %)

\- Performance relative : instrument moins indice, en points de pourcentage

\- Base 100 : liste de {"date", "ticker", "value"}, la première valeur vaut 100



\## Règles



\- Le dashboard ne télécharge rien et ne calcule rien : il lit le snapshot.

\- Les calculs ne contiennent aucun ticker ni symbole Yahoo.

\- Les tests n'appellent jamais Yahoo Finance.

