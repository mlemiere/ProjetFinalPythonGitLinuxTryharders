"""Financial calculations for MarketPulse.

Every series is a list of canonical rows (see docs/CONTRACT.md):
{"date": "YYYY-MM-DD", "ticker": "BLK", "open": ..., "high": ..., "low": ...,
 "close": ..., "volume": ...}

Returns are expressed in percent (6.48 means +6.48 %).
"""


def _check_not_empty(prices):
    """Raise a clear error when a series has no rows."""
    if not prices:
        raise ValueError("prices must not be empty")


def _index_by_date(prices):
    """Map each date to its row (if a date appears twice, the last row wins)."""
    return {row["date"]: row for row in prices}


def align_series(instrument_a, instrument_b, benchmark):
    """Keep only the dates present in the 3 series, sorted by date.

    Returns the 3 aligned lists in the same order as the arguments.
    If there is no common date, the 3 lists are empty.
    """
    a_by_date = _index_by_date(instrument_a)
    b_by_date = _index_by_date(instrument_b)
    bench_by_date = _index_by_date(benchmark)

    common_dates = sorted(set(a_by_date) & set(b_by_date) & set(bench_by_date))

    return (
        [a_by_date[d] for d in common_dates],
        [b_by_date[d] for d in common_dates],
        [bench_by_date[d] for d in common_dates],
    )


def calculate_period_return(prices):
    """Return between the first and the last close, in percent."""
    _check_not_empty(prices)
    first_close = prices[0]["close"]
    last_close = prices[-1]["close"]
    return (last_close / first_close - 1) * 100


def calculate_daily_returns(prices):
    """Daily simple returns, in percent.

    Returns a list of {"date", "ticker", "value"}. The first date has no
    previous close, so the list starts on the second date.
    """
    _check_not_empty(prices)
    returns = []
    for previous, current in zip(prices, prices[1:]):
        returns.append(
            {
                "date": current["date"],
                "ticker": current["ticker"],
                "value": (current["close"] / previous["close"] - 1) * 100,
            }
        )
    return returns


def calculate_base_100(prices):
    """Rebase the closes so that the first value is 100.

    Returns a list of {"date", "ticker", "value"}.
    """
    _check_not_empty(prices)
    first_close = prices[0]["close"]
    return [
        {
            "date": row["date"],
            "ticker": row["ticker"],
            "value": row["close"] / first_close * 100,
        }
        for row in prices
    ]


def calculate_relative_performance(instrument_return, benchmark_return):
    return 0.0


def calculate_volatility(prices):
    return 0.0


def calculate_max_drawdown(prices):
    return 0.0
