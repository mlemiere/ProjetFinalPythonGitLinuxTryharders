import csv

TICKERS = ["BLK", "MSFT", "SP500"]
COLONNES = ["date", "ticker", "open", "high", "low", "close", "volume"]


def lire_fichier(ticker):
    chemin = "data/sample/" + ticker + ".csv"
    fichier = open(chemin, encoding="utf-8")
    lignes = list(csv.DictReader(fichier))
    fichier.close()
    return lignes


def test_les_colonnes_sont_correctes():
    for ticker in TICKERS:
        lignes = lire_fichier(ticker)
        colonnes = list(lignes[0].keys())
        assert colonnes == COLONNES


def test_environ_un_an_de_donnees():
    for ticker in TICKERS:
        lignes = lire_fichier(ticker)
        assert len(lignes) >= 240
        assert len(lignes) <= 260


def test_le_ticker_est_canonique():
    for ticker in TICKERS:
        lignes = lire_fichier(ticker)
        for ligne in lignes:
            assert ligne["ticker"] == ticker
