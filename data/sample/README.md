\# Données d'exemple



Ces fichiers sont des données d'exemple hors ligne.

Ce ne sont pas des données LIVE.



\- Source : Yahoo Finance, via la bibliothèque yfinance

\- Date du téléchargement : 21/12/2026

\- Période : 1 an

\- Fréquence : journalière

\- Prix ajustés des dividendes et des splits (auto\_adjust=True)

\- Symboles Yahoo utilisés : BLK, MSFT, ^GSPC

\- ^GSPC est enregistré sous le ticker canonique SP500

\- Script qui a créé ces fichiers : scripts/create\_sample\_data.py



Ces fichiers servent :

\- aux tests automatiques (la CI n'appelle jamais Yahoo Finance)

\- de secours si Yahoo Finance ne répond pas



Dans ce cas, l'application doit indiquer clairement

qu'elle affiche des données d'exemple.

