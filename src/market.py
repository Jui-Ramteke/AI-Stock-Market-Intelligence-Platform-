import yfinance as yf
import pandas as pd

# =====================================================
# MARKET INDICES
# =====================================================

def get_market_overview():

    indices = {

        "S&P 500": "^GSPC",

        "NASDAQ": "^IXIC",

        "Dow Jones": "^DJI",

        "NIFTY 50": "^NSEI"
    }

    market_data = []

    for name, symbol in indices.items():

        try:

            data = yf.download(
                symbol,
                period="2d",
                progress=False
            )

            current_price = round(
                float(data["Close"].iloc[-1]),
                2
            )

            previous_price = round(
                float(data["Close"].iloc[-2]),
                2
            )

            change_percent = round(
                (
                    (current_price - previous_price)
                    / previous_price
                ) * 100,
                2
            )

            market_data.append({

                "Index": name,

                "Price": current_price,

                "Change %": change_percent
            })

        except:

            pass

    return pd.DataFrame(market_data)

# =====================================================
# TRENDING STOCKS
# =====================================================

def get_trending_stocks():

    trending = [

        "AAPL",
        "MSFT",
        "NVDA",
        "TSLA",
        "AMZN",
        "META",
        "GOOGL"
    ]

    trending_data = []

    for stock in trending:

        try:

            data = yf.download(
                stock,
                period="2d",
                progress=False
            )

            current_price = round(
                float(data["Close"].iloc[-1]),
                2
            )

            previous_price = round(
                float(data["Close"].iloc[-2]),
                2
            )

            change_percent = round(
                (
                    (current_price - previous_price)
                    / previous_price
                ) * 100,
                2
            )

            trending_data.append({

                "Ticker": stock,

                "Price": current_price,

                "Change %": change_percent
            })

        except:

            pass

    return pd.DataFrame(trending_data)