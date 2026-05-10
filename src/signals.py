def generate_trading_signal(df):

    # =====================================================
    # LATEST VALUES
    # =====================================================

    latest_rsi = df["RSI"].iloc[-1]

    latest_macd = df["MACD"].iloc[-1]

    latest_macd_signal = df["MACD_SIGNAL"].iloc[-1]

    latest_sma20 = df["SMA20"].iloc[-1]

    latest_sma50 = df["SMA50"].iloc[-1]

    # =====================================================
    # DEFAULT SIGNAL
    # =====================================================

    signal = "HOLD"

    signal_reason = (
        "Market conditions are currently neutral."
    )

    # =====================================================
    # BUY CONDITIONS
    # =====================================================

    if (

        latest_rsi < 30

        and latest_macd > latest_macd_signal

        and latest_sma20 > latest_sma50
    ):

        signal = "BUY"

        signal_reason = """
        RSI indicates oversold conditions,
        MACD crossover is bullish,
        and short-term momentum is strong.
        """

    # =====================================================
    # SELL CONDITIONS
    # =====================================================

    elif (

        latest_rsi > 70

        and latest_macd < latest_macd_signal

        and latest_sma20 < latest_sma50
    ):

        signal = "SELL"

        signal_reason = """
        RSI indicates overbought conditions,
        MACD crossover is bearish,
        and momentum is weakening.
        """

    return {

        "signal": signal,

        "reason": signal_reason,

        "rsi": latest_rsi,

        "macd": latest_macd,

        "macd_signal": latest_macd_signal
    }