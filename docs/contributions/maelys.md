# Contribution de Maelys (@mlemiere)

## Ce que j'ai fait

J'étais responsable des calculs financiers. J'ai remplacé les 7 fonctions provisoires de `src/analytics/comparison.py` par les vrais calculs, en suivant le contrat de `docs/CONTRACT.md`. J'ai aussi configuré le dépôt (collaborateurs, protection de `main` avec une review et les checks `lint` et `test` obligatoires).

- Issues : [#19](https://github.com/mlemiere/esilv-marketpulse-IF7-t01/issues/19) et [#21](https://github.com/mlemiere/esilv-marketpulse-IF7-t01/issues/21)
- Pull Requests : [#20](https://github.com/mlemiere/esilv-marketpulse-IF7-t01/pull/20) (alignement, rendements, base 100) et [#25](https://github.com/mlemiere/esilv-marketpulse-IF7-t01/pull/25) (performance relative, volatilité, drawdown)

## Mes choix

- Tous les calculs se font sur les dates communes aux trois séries. S'il n'y en a aucune, `align_series` renvoie trois listes vides et le dashboard affiche un message.
- Les résultats sont en pourcentage (6.48 = +6.48 %), comme prévu dans le contrat. La performance relative est en points de pourcentage : rendement de l'instrument moins rendement de l'indice.
- La volatilité est annualisée : écart-type des rendements journaliers multiplié par la racine de 252 (jours de bourse par an). Avec moins de 2 rendements, elle vaut 0.
- Le drawdown maximal est la plus forte baisse depuis un sommet. Il vaut 0 ou un nombre négatif (-25 = baisse de 25 %).
- Les fonctions ne contiennent aucun ticker : elles marchent pour n'importe quelle série.

## Résultat et test

- 15 tests dans `tests/test_comparison.py`, sur de petites séries faites à la main (valeurs connues, dates non alignées, série vide, prix constants).
- Sur les données d'exemple, sur un an : volatilité de 28.6 % pour BLK, 35.3 % pour MSFT et 15.8 % pour le S&P 500.

```bash
python -m pytest -q tests/test_comparison.py
```

## Mes reviews

- [#2](https://github.com/mlemiere/esilv-marketpulse-IF7-t01/pull/2#pullrequestreview-6445123231) : squelette du dépôt (Jeanne)
- [#24](https://github.com/mlemiere/esilv-marketpulse-IF7-t01/pull/24#pullrequestreview-6481665777) : téléchargement Yahoo Finance (Esther)