import csv
from pathlib import Path

import yfinance as yf

dossier = Path("data/sample")
dossier.mkdir(parents=True, exist_ok=True)

series = {"BLK": "BLK", "MSFT": "MSFT", "SP500": "^GSPC"}

for ticker, symbole in series.items():
    action = yf.Ticker(symbole)
    historique = action.history(period="1y", interval="1d", auto_adjust=True)

    chemin = dossier / (ticker + ".csv")
    fichier = open(chemin, "w", newline="", encoding="utf-8")
    writer = csv.writer(fichier)
    writer.writerow(["date", "ticker", "open", "high", "low", "close", "volume"])

    for date, ligne in historique.iterrows():
        date_texte = date.strftime("%Y-%m-%d")
        ouverture = round(float(ligne["Open"]), 4)
        plus_haut = round(float(ligne["High"]), 4)
        plus_bas = round(float(ligne["Low"]), 4)
        cloture = round(float(ligne["Close"]), 4)
        volume = int(ligne["Volume"])
        writer.writerow(
            [date_texte, ticker, ouverture, plus_haut, plus_bas, cloture, volume]
        )

    fichier.close()
    print(chemin, ":", len(historique), "lignes")
