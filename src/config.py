from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[1]
SAMPLE_DIR = ROOT_DIR / "data" / "sample"

INSTRUMENT_A = {"ticker": "BLK", "name": "BlackRock", "yahoo_symbol": "BLK"}
INSTRUMENT_B = {"ticker": "MSFT", "name": "Microsoft", "yahoo_symbol": "MSFT"}
BENCHMARK = {"ticker": "SP500", "name": "S&P 500", "yahoo_symbol": "^GSPC"}

PERIOD = "1y"
INTERVAL = "1d"
LOOKBACK_LABEL = "1 year"
INTERVAL_LABEL = "Daily"
