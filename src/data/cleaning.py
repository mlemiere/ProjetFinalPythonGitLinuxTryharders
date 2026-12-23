import math


def clean_prices(rows):
    valid_rows = []
    for row in rows:
        close = row["close"]
        if close is None:
            continue
        if math.isnan(close):
            continue
        if close <= 0:
            continue
        valid_rows.append(row)
    valid_rows.sort(key=lambda row: row["date"])
    cleaned_rows = []
    seen_dates = []
    for row in valid_rows:
        if row["date"] in seen_dates:
            continue
        seen_dates.append(row["date"])
        cleaned_rows.append(row)
    return cleaned_rows
