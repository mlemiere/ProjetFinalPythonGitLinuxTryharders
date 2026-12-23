# MarketPulse - Cahier des charges initial

## 1. Équipe

- Équipe Tryharders, groupe IF7, équipe T01.
- Dépôt : https://github.com/mlemiere/esilv-marketpulse-IF7-t01
- Début du projet : 21/12/2026.
- Référente de l'équipe : Maelys (@mlemiere).
- Validation de l'univers par l'intervenant : choix déclaré dans le tableau de suivi du cours (onglet « PROJET FINAL »).

Rôles :
- Jeanne Espinos (@jeannespinos) : socle du dépôt, contrat des fonctions, CI, données d'exemple, scripts Linux, README. Aide aussi sur le nettoyage des données et les calculs financiers.
- Esther (@ecetere) : récupération des données Yahoo Finance, nettoyage, gestion des erreurs.
- Maelys (@mlemiere) : calculs financiers (alignement des dates, rendements, base 100, indicateurs de risque).
- Léopold (@LeoBch55) : snapshot de l'application et dashboard Dash.

Chaque Pull Request est relue par un autre membre que son auteur.

## 2. Question financière

Sur la dernière année, BlackRock (un gestionnaire d'actifs) et Microsoft (une grande valeur technologique) ont-elles fait mieux ou moins bien que le marché américain, représenté par le S&P 500 ?

Le dashboard s'adresse à un étudiant ou à un investisseur qui veut voir en un coup d'œil si ces deux actions ont battu le marché, et avec quel niveau de risque.

## 3. Univers choisi

- Indice de référence : S&P 500 (symbole Yahoo ^GSPC, ticker utilisé dans le code : SP500)
- Instrument A : BlackRock (BLK), coté au NYSE
- Instrument B : Microsoft (MSFT), coté au Nasdaq

Pourquoi ce choix :
- Les deux actions font partie du S&P 500, c'est donc leur indice de référence naturel.
- Elles appartiennent à deux secteurs différents (finance et technologie), ce qui rend la comparaison intéressante.
- Les trois séries sont en dollars et suivent le même calendrier de cotation américain, ce qui facilite l'alignement des dates.
- Apple, utilisée en TD, est exclue comme le demande le sujet.

Source des données : Yahoo Finance, via la bibliothèque yfinance.

## 4. Données

- Période : 1 an
- Fréquence : journalière
- Champs utilisés : date, open, high, low, close, volume
- Prix ajustés des dividendes et des splits, ce qui est important pour BlackRock qui verse des dividendes
- Format commun à tout le code : voir docs/CONTRACT.md

Gestion des cas particuliers :
- Jours non cotés (week-ends, jours fériés américains) : ils n'existent dans aucune des trois séries, il n'y a rien à corriger.
- Dates manquantes : on garde uniquement les dates présentes dans les trois séries. On n'invente pas de valeurs.
- Yahoo Finance indisponible : l'application utilise les données d'exemple du dossier data/sample et l'indique clairement à l'écran.

## 5. Indicateurs et dashboard

Indicateurs calculés pour BlackRock, Microsoft et le S&P 500 :
- performance sur la période, en %
- écart de performance face à l'indice, en points de pourcentage
- volatilité annualisée, en %
- baisse maximale depuis un sommet (drawdown maximal), en %

Organisation de la page, de haut en bas :
1. Le titre, la source des données, la période et la fréquence.
2. Un menu pour choisir la période affichée (1 mois, 3 mois, 6 mois, 1 an).
3. Les indicateurs de chaque actif.
4. Le graphique des trois courbes en base 100.
5. Un message si les données sont incomplètes ou si ce sont des données d'exemple.

## 6. Organisation du travail

Toutes les tâches sont suivies dans les [Issues GitHub du dépôt](https://github.com/mlemiere/esilv-marketpulse-IF7-t01/issues?q=is%3Aissue). Chaque Issue indique l'objectif, les critères d'acceptation, la personne qui développe et celle qui relit.

Chaque fonctionnalité suit le même circuit : Issue, branche, Pull Request, relecture par un autre membre, puis merge dans main. La branche main est protégée : personne ne peut y pousser directement.

## 7. Lancement et tests

Depuis un terminal Linux (ou Codespaces) :

```bash
./scripts/setup.sh
./scripts/run_tests.sh
./scripts/run_app.sh
```

La CI GitHub Actions lance ruff et pytest à chaque Pull Request, sans se connecter à Yahoo Finance.

## 8. Risques et limites

Risques :
- Yahoo Finance peut être indisponible ou changer son format. Les données d'exemple servent alors de secours, et les tests n'en dépendent pas.
- Une série peut avoir des dates en moins. L'alignement sur les dates communes règle ce problème.

Dépendances externes : yfinance, dash et plotly pour l'application, pytest et ruff pour la qualité du code.

Hors du périmètre :
- Bloomberg, car l'équipe n'a pas d'accès autorisé
- le déploiement en ligne et Docker
- tout conseil en investissement : le projet compare uniquement des performances passées