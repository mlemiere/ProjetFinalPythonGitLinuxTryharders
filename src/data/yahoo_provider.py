from src.data.sample_provider import load_sample_prices


def fetch_yahoo_prices(symbol, canonical_ticker, period="1y", interval="1d"):
    return load_sample_prices(canonical_ticker)
