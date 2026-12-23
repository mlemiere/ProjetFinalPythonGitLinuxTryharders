# Contribution d'Esther (@ecetere)

## Ce que j'ai fait

J'étais responsable des données. J'ai remplacé la fonction provisoire `fetch_yahoo_prices` par le vrai téléchargement Yahoo Finance pour BLK, MSFT et le S&P 500, sur un an.

- Issue : [#23](https://github.com/mlemiere/esilv-marketpulse-IF7-t01/issues/23)
- Pull Request : [#24](https://github.com/mlemiere/esilv-marketpulse-IF7-t01/pull/24)
- Correction de la documentation : [#27](https://github.com/mlemiere/esilv-marketpulse-IF7-t01/pull/27)

## Mes choix

- Les prix sont ajustés (`auto_adjust=True`), pour que les dividendes et les splits ne faussent pas les rendements.
- Les lignes sont nettoyées avec `clean_prices` : pas de prix vide, nul ou négatif, et une seule ligne par date.
- Si Yahoo ne répond pas, la fonction lève une erreur. L'application passe alors aux données d'exemple et l'affiche. On ne présente donc jamais des données d'exemple comme des vraies.

## Résultat et test

- Le 23/12/2026, le script a téléchargé 251 jours pour chacune des trois séries.
- Les 5 tests remplacent Yahoo par un faux, donc ils marchent sans internet et dans la CI.

```bash
python -m pytest -q
python -m scripts.download_data
```

## Mes reviews

- [#16](https://github.com/mlemiere/esilv-marketpulse-IF7-t01/pull/16) : nettoyage des prix (Jeanne)
- [#18](https://github.com/mlemiere/esilv-marketpulse-IF7-t01/pull/18) : snapshot et dashboard (Léopold)
- [#20](https://github.com/mlemiere/esilv-marketpulse-IF7-t01/pull/20) : calculs financiers (Maelys)