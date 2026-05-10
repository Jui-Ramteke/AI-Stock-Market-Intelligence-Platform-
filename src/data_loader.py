import yfinance as yf
import pandas as pd


def load_stock_data(ticker, period):

    data = yf.download(
        ticker,
        period=period,
        auto_adjust=True
    )

    data.reset_index(inplace=True)

    # FIX MULTI-INDEX COLUMNS

    if isinstance(data.columns, pd.MultiIndex):

        data.columns = data.columns.get_level_values(0)

    # ENSURE NUMERIC COLUMNS

    numeric_columns = [
        "Open",
        "High",
        "Low",
        "Close",
        "Volume"
    ]

    for col in numeric_columns:

        data[col] = pd.to_numeric(
            data[col],
            errors="coerce"
        )

    data.dropna(inplace=True)

    return data