# Contribution de Léopold (@LeoBch55)

## Ce que j'ai fait

J'étais responsable du snapshot et du dashboard Dash, puis de la version finale (test sur un clone propre et tag v1.0.0).

- Issue : [#17](https://github.com/mlemiere/esilv-marketpulse-IF7-t01/issues/17)
- Pull Request : [#18](https://github.com/mlemiere/esilv-marketpulse-IF7-t01/pull/18)

## Mes choix

- `build_market_snapshot()` (src/app/snapshot.py) est le seul endroit qui relie les données et les calculs. Il charge les 3 séries avec `fetch_yahoo_prices`, garde les dates communes avec `align_series`, puis calcule pour chaque période (1 mois, 3 mois, 6 mois, 1 an) la base 100 et les indicateurs avec `src/analytics/comparison.py`.
- Si Yahoo Finance échoue pour une seule des 3 séries, les 3 passent sur les données d'exemple. On ne mélange jamais des vrais prix et des prix d'exemple, et un bandeau indique que ce ne sont pas des données LIVE.
- Le dashboard (src/app/dashboard.py) lit uniquement le snapshot : il ne télécharge rien et ne calcule rien. Changer de période ne relance aucun calcul, on affiche simplement la période déjà calculée.
- La page montre le titre, les 2 actions et l'indice, la source, la période, la fréquence, les unités, un menu de période, une carte d'indicateurs par actif et les 3 courbes en base 100.

## Résultat et test

- Le 23/12/2026, le dashboard affiche les vraies données Yahoo Finance pour BLK, MSFT et le S&P 500, avec les calculs de Maelys, sans bandeau « données d'exemple ».
- `tests/test_snapshot.py` remplace Yahoo et les données d'exemple par de fausses séries faites à la main : cas normal, Yahoo en panne, Yahoo vide, aucune donnée, filtre de période.
- `tests/test_dashboard.py` construit un snapshot à la main et vérifie les 3 courbes en base 100, les cartes d'indicateurs et les messages.
- Aucun test n'appelle Yahoo Finance, donc ils tournent sans internet et dans la CI.

```bash
python -m pytest -q
python -m src.app.dashboard
```

## Mes reviews

- [#4](https://github.com/mlemiere/esilv-marketpulse-IF7-t01/pull/4) : CI GitHub Actions (Jeanne)
- [#6](https://github.com/mlemiere/esilv-marketpulse-IF7-t01/pull/6) : config commune et contrat des fonctions (Jeanne)
- [#12](https://github.com/mlemiere/esilv-marketpulse-IF7-t01/pull/12) : cahier des charges (Jeanne)
