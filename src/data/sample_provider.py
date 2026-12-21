import csv

from src.config import SAMPLE_DIR


def load_sample_prices(canonical_ticker):
    path = SAMPLE_DIR / f"{canonical_ticker}.csv"
    rows = []
    with open(path, encoding="utf-8") as file:
        for row in csv.DictReader(file):
            rows.append(
                {
                    "date": row["date"],
                    "ticker": row["ticker"],
                    "open": float(row["open"]),
                    "high": float(row["high"]),
                    "low": float(row["low"]),
                    "close": float(row["close"]),
                    "volume": int(row["volume"]),
                }
            )
    return rows
