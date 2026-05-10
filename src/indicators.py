from ta.momentum import RSIIndicator
from ta.trend import MACD
from ta.volatility import BollingerBands


def calculate_indicators(df):

    # =====================================================
    # MOVING AVERAGES
    # =====================================================

    df["SMA20"] = (
        df["Close"]
        .rolling(window=20)
        .mean()
    )

    df["SMA50"] = (
        df["Close"]
        .rolling(window=50)
        .mean()
    )

    # =====================================================
    # RSI
    # =====================================================

    rsi_indicator = RSIIndicator(
        close=df["Close"],
        window=14
    )

    df["RSI"] = rsi_indicator.rsi()

    # =====================================================
    # MACD
    # =====================================================

    macd = MACD(
        close=df["Close"]
    )

    df["MACD"] = macd.macd()

    df["MACD_SIGNAL"] = (
        macd.macd_signal()
    )

    # =====================================================
    # BOLLINGER BANDS
    # =====================================================

    bollinger = BollingerBands(
        close=df["Close"],
        window=20,
        window_dev=2
    )

    df["BB_HIGH"] = (
        bollinger.bollinger_hband()
    )

    df["BB_LOW"] = (
        bollinger.bollinger_lband()
    )

    # =====================================================
    # DAILY RETURNS
    # =====================================================

    df["Daily Return"] = (
        df["Close"].pct_change()
    )

    return df