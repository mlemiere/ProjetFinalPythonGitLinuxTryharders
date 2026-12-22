def align_series(instrument_a, instrument_b, benchmark):
    return instrument_a, instrument_b, benchmark


def calculate_period_return(prices):
    return 0.0


def calculate_daily_returns(prices):
    return []


def calculate_base_100(prices):
    return [
        {"date": row["date"], "ticker": row["ticker"], "value": 100.0} for row in prices
    ]


def calculate_relative_performance(instrument_return, benchmark_return):
    return 0.0


def calculate_volatility(prices):
    return 0.0


def calculate_max_drawdown(prices):
    return 0.0
