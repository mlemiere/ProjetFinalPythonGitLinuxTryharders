import yfinance as yf

from src.data.cleaning import clean_prices


def fetch_yahoo_prices(symbol, canonical_ticker, period="1y", interval="1d"):
    history = yf.Ticker(symbol).history(
        period=period,
        interval=interval,
        auto_adjust=True,
    )

    if history.empty:
        raise ValueError(f"No Yahoo Finance data returned for {symbol}")

    # A missing volume (NaN) cannot be converted to int
    history = history.fillna({"Volume": 0})

    rows = []
    for timestamp, row in history.iterrows():
        rows.append(
            {
                "date": timestamp.strftime("%Y-%m-%d"),
                "ticker": canonical_ticker,
                "open": float(row["Open"]),
                "high": float(row["High"]),
                "low": float(row["Low"]),
                "close": float(row["Close"]),
                "volume": int(row["Volume"]),
            }
        )

    cleaned_rows = clean_prices(rows)
    if not cleaned_rows:
        raise ValueError(f"No valid Yahoo Finance price for {symbol}")

    return cleaned_rows
