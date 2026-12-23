"""Download the latest prices: python -m scripts.download_data"""

import csv

from src.config import BENCHMARK, INSTRUMENT_A, INSTRUMENT_B, INTERVAL, PERIOD, ROOT_DIR
from src.data.yahoo_provider import fetch_yahoo_prices

OUTPUT_DIR = ROOT_DIR / "data" / "downloads"
COLUMNS = ["date", "ticker", "open", "high", "low", "close", "volume"]


def main():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    for asset in [INSTRUMENT_A, INSTRUMENT_B, BENCHMARK]:
        ticker = asset["ticker"]
        try:
            rows = fetch_yahoo_prices(asset["yahoo_symbol"], ticker, PERIOD, INTERVAL)
        except Exception as error:
            print(f"{ticker}: download failed ({error})")
            print("The sample data in data/sample can be used instead.")
            continue

        path = OUTPUT_DIR / f"{ticker}.csv"
        with open(path, "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=COLUMNS)
            writer.writeheader()
            writer.writerows(rows)
        print(f"{ticker}: {len(rows)} rows saved in {path}")


if __name__ == "__main__":
    main()
