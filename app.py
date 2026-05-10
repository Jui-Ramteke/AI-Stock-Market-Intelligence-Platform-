import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
import yfinance as yf

from src.data_loader import load_stock_data
from src.indicators import calculate_indicators
from src.signals import generate_trading_signal
from src.forecasting import generate_forecast

from src.market import (
    get_market_overview,
    get_trending_stocks
)

from src.utils import (
    create_watchlist_table,
    add_to_watchlist,
    get_watchlist,
    remove_from_watchlist
)

# =========================================================
# PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="AI Stock Market Intelligence Platform",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =========================================================
# LOAD CSS
# =========================================================

def load_css():

    with open("assets/styles.css") as f:

        st.markdown(
            f"<style>{f.read()}</style>",
            unsafe_allow_html=True
        )

load_css()

# =========================================================
# INITIALIZE DATABASE
# =========================================================

create_watchlist_table()

# =========================================================
# SIDEBAR
# =========================================================

st.sidebar.title("📊 Navigation")

st.sidebar.markdown("""

### 🚀 FinSight AI

Professional Financial
Analytics Platform

---
""")

page = st.sidebar.radio(
    "Go To",
    [
        "Dashboard",
        "Stock Analysis",
        "Portfolio Analytics",
        "AI Forecasting",
        "Technical Indicators",
        "Watchlist"
    ]
)

st.sidebar.markdown("---")

ticker = st.sidebar.text_input(
    "Enter Stock Ticker",
    "AAPL"
)

period = st.sidebar.selectbox(
    "Select Time Period",
    ["1mo", "3mo", "6mo", "1y", "2y", "5y"]
)

# =========================================================
# LOAD DATA
# =========================================================

df = load_stock_data(
    ticker,
    period
)

# =========================================================
# ERROR HANDLING
# =========================================================

if df.empty:

    st.error(
        "No data found. Please enter a valid stock ticker."
    )

    st.stop()

# =========================================================
# KPI CALCULATIONS
# =========================================================

current_price = round(
    float(df["Close"].iloc[-1]),
    2
)

previous_close = round(
    float(df["Close"].iloc[-2]),
    2
)

price_change = round(
    current_price - previous_close,
    2
)

percent_change = round(
    (price_change / previous_close) * 100,
    2
)

high_price = round(
    float(df["High"].max()),
    2
)

low_price = round(
    float(df["Low"].min()),
    2
)

volume = int(
    float(df["Volume"].iloc[-1])
)

# =========================================================
# CALCULATE INDICATORS
# =========================================================

df = calculate_indicators(df)

# =========================================================
# GENERATE SIGNALS
# =========================================================

signal_data = generate_trading_signal(df)

signal = signal_data["signal"]

signal_reason = signal_data["reason"]

latest_rsi = signal_data["rsi"]

latest_macd = signal_data["macd"]

# =========================================================
# DASHBOARD PAGE
# =========================================================

if page == "Dashboard":

    # =====================================================
    # HERO SECTION
    # =====================================================

    st.markdown("""
    <div style='
        padding: 35px;
        border-radius: 24px;
        background:
            linear-gradient(
                135deg,
                rgba(0,194,255,0.25),
                rgba(0,102,255,0.18)
            );
        border:
            1px solid rgba(255,255,255,0.08);
        backdrop-filter: blur(18px);
        margin-bottom: 25px;
    '>

    <h1 style='
        margin-bottom: 10px;
    '>
    📈 AI Stock Market Intelligence Platform
    </h1>

    <h4 style='
        color: #d1d5db;
    '>
    Real-Time Financial Analytics,
    AI Forecasting,
    Portfolio Optimization &
    Technical Intelligence Dashboard
    </h4>

    </div>
    """, unsafe_allow_html=True)

    st.divider()

    # =====================================================
    # KPI CARDS
    # =====================================================

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Current Price",
        f"${current_price}",
        f"{percent_change}%"
    )

    col2.metric(
        "Highest Price",
        f"${high_price}"
    )

    col3.metric(
        "Lowest Price",
        f"${low_price}"
    )

    col4.metric(
        "Volume",
        f"{volume:,}"
    )

    st.divider()

    # =====================================================
    # LIVE MARKET OVERVIEW
    # =====================================================

    st.subheader("🌍 Live Market Overview")

    market_df = get_market_overview()

    if not market_df.empty:

        market_cols = st.columns(
            len(market_df)
        )

        for idx, row in market_df.iterrows():

            with market_cols[idx]:

                st.metric(
                    row["Index"],
                    row["Price"],
                    f"{row['Change %']}%"
                )

    st.divider()

    # =====================================================
    # AI SIGNAL PANEL
    # =====================================================

    st.subheader("🧠 AI Trading Signal")

    signal_col1, signal_col2 = st.columns([1, 2])

    with signal_col1:

        if signal == "BUY":

            st.success(f"### 📈 {signal}")

        elif signal == "SELL":

            st.error(f"### 📉 {signal}")

        else:

            st.warning(f"### ⚠️ {signal}")

    with signal_col2:

        st.info(signal_reason)

    st.divider()

    # =====================================================
    # TRENDING STOCKS
    # =====================================================

    st.subheader("🔥 Trending Stocks")

    trending_df = get_trending_stocks()

    if not trending_df.empty:

        st.dataframe(
            trending_df,
            use_container_width=True
        )

    st.divider()

    # =====================================================
    # STOCK PRICE CHART
    # =====================================================

    st.subheader(
        f"📊 {ticker} Stock Price Trend"
    )

    fig = px.line(
        df,
        x="Date",
        y="Close",
        title=f"{ticker} Closing Price",
        template="plotly_dark"
    )

    fig.update_traces(
        line=dict(width=3)
    )

    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        hovermode="x unified",
        height=500
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.divider()

    # =====================================================
    # DATA PREVIEW
    # =====================================================

    st.subheader("📄 Dataset Preview")

    st.dataframe(
        df.tail(),
        use_container_width=True
    )

    # =====================================================
    # DOWNLOAD STOCK DATA
    # =====================================================

    csv = df.to_csv(
        index=False
    ).encode("utf-8")

    st.download_button(
        label="📥 Download Stock Dataset",
        data=csv,
        file_name=f"{ticker}_stock_data.csv",
        mime="text/csv"
    )

    st.success(
        "Live stock data loaded successfully!"
    )

# =========================================================
# STOCK ANALYSIS PAGE
# =========================================================

elif page == "Stock Analysis":

    st.title("📊 Advanced Stock Analysis")

    st.markdown(f"## Analysis for {ticker}")

    st.divider()

    # =====================================================
    # CANDLESTICK CHART
    # =====================================================

    st.subheader("🕯️ Candlestick Chart")

    candle_fig = go.Figure(
        data=[
            go.Candlestick(
                x=df["Date"],
                open=df["Open"],
                high=df["High"],
                low=df["Low"],
                close=df["Close"],
                name="Candlestick"
            )
        ]
    )

    candle_fig.update_layout(
        template="plotly_dark",
        height=700,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        xaxis_rangeslider_visible=False
    )

    st.plotly_chart(
        candle_fig,
        use_container_width=True
    )

    st.divider()

    # =====================================================
    # RETURNS DISTRIBUTION
    # =====================================================

    st.subheader(
        "📉 Daily Return Distribution"
    )

    returns_fig = px.histogram(
        df,
        x="Daily Return",
        nbins=50,
        template="plotly_dark",
        title="Daily Return Analysis"
    )

    returns_fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)"
    )

    st.plotly_chart(
        returns_fig,
        use_container_width=True
    )

# =========================================================
# PORTFOLIO ANALYTICS PAGE
# =========================================================

elif page == "Portfolio Analytics":

    st.title("💼 Portfolio Analytics")

    st.markdown("""
    ### Advanced Multi-Stock Portfolio Analysis
    """)

    st.divider()

    portfolio_stocks = st.text_input(
        "Enter Stock Symbols (comma separated)",
        "AAPL,MSFT,TSLA,NVDA"
    )

    stock_list = [
        stock.strip().upper()
        for stock in portfolio_stocks.split(",")
    ]

    st.write("### Selected Portfolio")

    st.write(stock_list)

    st.divider()

    portfolio_data = yf.download(
        stock_list,
        period="1y",
        auto_adjust=True
    )["Close"]

    portfolio_data.dropna(inplace=True)

    returns = portfolio_data.pct_change()

    returns.dropna(inplace=True)

    weights = np.array(
        [1 / len(stock_list)] * len(stock_list)
    )

    annual_return = np.sum(
        returns.mean() * weights
    ) * 252

    covariance_matrix = (
        returns.cov() * 252
    )

    portfolio_volatility = np.sqrt(
        np.dot(
            weights.T,
            np.dot(covariance_matrix, weights)
        )
    )

    risk_free_rate = 0.02

    sharpe_ratio = (
        annual_return - risk_free_rate
    ) / portfolio_volatility

    if portfolio_volatility < 0.15:

        risk_level = "Low Risk"

    elif portfolio_volatility < 0.30:

        risk_level = "Moderate Risk"

    else:

        risk_level = "High Risk"

    diversification_score = round(
        len(stock_list) * 10,
        2
    )

    # KPI CARDS

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Annual Return",
        f"{annual_return:.2%}"
    )

    col2.metric(
        "Portfolio Volatility",
        f"{portfolio_volatility:.2%}"
    )

    col3.metric(
        "Sharpe Ratio",
        round(sharpe_ratio, 2)
    )

    col4.metric(
        "Risk Level",
        risk_level
    )

    st.divider()

    # PORTFOLIO ALLOCATION

    st.subheader("📊 Portfolio Allocation")

    allocation_df = pd.DataFrame({

        "Stock": stock_list,

        "Allocation": weights * 100
    })

    pie_fig = px.pie(
        allocation_df,
        values="Allocation",
        names="Stock",
        title="Portfolio Allocation",
        template="plotly_dark"
    )

    st.plotly_chart(
        pie_fig,
        use_container_width=True
    )

    st.divider()

    # PERFORMANCE

    st.subheader("📈 Portfolio Performance")

    cumulative_returns = (
        (1 + returns).cumprod()
    )

    performance_fig = px.line(
        cumulative_returns,
        template="plotly_dark",
        title="Portfolio Stock Performance"
    )

    st.plotly_chart(
        performance_fig,
        use_container_width=True
    )

    st.divider()

    # HEATMAP

    st.subheader("🔥 Correlation Heatmap")

    correlation_matrix = returns.corr()

    heatmap_fig = px.imshow(
        correlation_matrix,
        text_auto=True,
        color_continuous_scale="Blues",
        template="plotly_dark"
    )

    st.plotly_chart(
        heatmap_fig,
        use_container_width=True
    )

    st.divider()

    # AI INSIGHTS

    st.subheader("🧠 AI Portfolio Insights")

    insight_col1, insight_col2 = st.columns(2)

    with insight_col1:

        st.info(f"""
        Diversification Score:
        {diversification_score}/100
        """)

    with insight_col2:

        st.info(f"""
        Portfolio Risk Classification:
        {risk_level}
        """)

    if sharpe_ratio > 1:

        st.success("""
        📈 Portfolio Assessment:
        Strong risk-adjusted returns.
        """)

    elif sharpe_ratio > 0.5:

        st.warning("""
        ⚠️ Portfolio Assessment:
        Moderate portfolio performance.
        """)

    else:

        st.error("""
        📉 Portfolio Assessment:
        Weak risk-adjusted performance.
        """)

    st.divider()

    # DOWNLOAD REPORT

    portfolio_report = pd.DataFrame({

        "Metric": [
            "Annual Return",
            "Portfolio Volatility",
            "Sharpe Ratio",
            "Risk Level",
            "Diversification Score"
        ],

        "Value": [
            f"{annual_return:.2%}",
            f"{portfolio_volatility:.2%}",
            round(sharpe_ratio, 2),
            risk_level,
            diversification_score
        ]
    })

    portfolio_csv = (
        portfolio_report.to_csv(
            index=False
        ).encode("utf-8")
    )

    st.download_button(
        label="📥 Download Portfolio Report",
        data=portfolio_csv,
        file_name="portfolio_report.csv",
        mime="text/csv"
    )

# =========================================================
# AI FORECASTING PAGE
# =========================================================

elif page == "AI Forecasting":

    st.title("🤖 AI Forecasting")

    st.markdown("""
    ### AI-Based Future Stock Prediction
    """)

    st.divider()

    forecast_days = st.slider(
        "Select Forecast Period (Days)",
        7,
        90,
        30
    )

    st.divider()

    with st.spinner(
        "Training AI forecasting model..."
    ):

        prophet_df, forecast = (
            generate_forecast(
                df,
                forecast_days
            )
        )

    st.success(
        "AI forecasting completed successfully!"
    )

    st.divider()

    # FORECAST CHART

    st.subheader("📈 AI Forecast Chart")

    forecast_fig = go.Figure()

    forecast_fig.add_trace(
        go.Scatter(
            x=prophet_df["ds"],
            y=prophet_df["y"],
            mode="lines",
            name="Actual Price"
        )
    )

    forecast_fig.add_trace(
        go.Scatter(
            x=forecast["ds"],
            y=forecast["yhat"],
            mode="lines",
            name="Predicted Price"
        )
    )

    forecast_fig.add_trace(
        go.Scatter(
            x=forecast["ds"],
            y=forecast["yhat_upper"],
            mode="lines",
            line=dict(width=0),
            showlegend=False
        )
    )

    forecast_fig.add_trace(
        go.Scatter(
            x=forecast["ds"],
            y=forecast["yhat_lower"],
            mode="lines",
            fill="tonexty",
            name="Confidence Interval"
        )
    )

    forecast_fig.update_layout(
        template="plotly_dark",
        title=f"{ticker} AI Forecast",
        height=700
    )

    st.plotly_chart(
        forecast_fig,
        use_container_width=True
    )

    st.divider()

    # FORECAST DATA

    st.subheader("📄 Forecast Dataset")

    forecast_data = forecast[
        [
            "ds",
            "yhat",
            "yhat_lower",
            "yhat_upper"
        ]
    ].tail(forecast_days)

    st.dataframe(
        forecast_data,
        use_container_width=True
    )

    forecast_csv = (
        forecast_data.to_csv(
            index=False
        ).encode("utf-8")
    )

    st.download_button(
        label="📥 Download Forecast Dataset",
        data=forecast_csv,
        file_name=f"{ticker}_forecast.csv",
        mime="text/csv"
    )

    st.divider()

    # AI INSIGHTS

    latest_prediction = round(
        forecast["yhat"].iloc[-1],
        2
    )

    current_actual = round(
        prophet_df["y"].iloc[-1],
        2
    )

    prediction_change = round(
        (
            (latest_prediction - current_actual)
            / current_actual
        ) * 100,
        2
    )

    st.subheader("🧠 AI Insights")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Current Price",
        f"${current_actual}"
    )

    col2.metric(
        "Predicted Price",
        f"${latest_prediction}"
    )

    col3.metric(
        "Forecast Change",
        f"{prediction_change}%"
    )

# =========================================================
# TECHNICAL INDICATORS PAGE
# =========================================================

elif page == "Technical Indicators":

    st.title("📉 Technical Indicators")

    st.markdown("""
    ### Technical Market Analysis
    """)

    # MOVING AVERAGES

    st.subheader("📊 Moving Average Analysis")

    indicator_fig = go.Figure()

    indicator_fig.add_trace(
        go.Scatter(
            x=df["Date"],
            y=df["Close"],
            mode="lines",
            name="Close Price"
        )
    )

    indicator_fig.add_trace(
        go.Scatter(
            x=df["Date"],
            y=df["SMA20"],
            mode="lines",
            name="20-Day SMA"
        )
    )

    indicator_fig.add_trace(
        go.Scatter(
            x=df["Date"],
            y=df["SMA50"],
            mode="lines",
            name="50-Day SMA"
        )
    )

    indicator_fig.update_layout(
        template="plotly_dark",
        title="Moving Average Analysis",
        height=600
    )

    st.plotly_chart(
        indicator_fig,
        use_container_width=True
    )

    st.divider()

    # RSI

    st.subheader("📈 RSI Indicator")

    rsi_fig = px.line(
        df,
        x="Date",
        y="RSI",
        title="Relative Strength Index (RSI)",
        template="plotly_dark"
    )

    rsi_fig.add_hline(
        y=70,
        line_dash="dash",
        line_color="red"
    )

    rsi_fig.add_hline(
        y=30,
        line_dash="dash",
        line_color="green"
    )

    st.plotly_chart(
        rsi_fig,
        use_container_width=True
    )

    st.divider()

    # MACD

    st.subheader("📊 MACD Indicator")

    macd_fig = go.Figure()

    macd_fig.add_trace(
        go.Scatter(
            x=df["Date"],
            y=df["MACD"],
            mode="lines",
            name="MACD"
        )
    )

    macd_fig.add_trace(
        go.Scatter(
            x=df["Date"],
            y=df["MACD_SIGNAL"],
            mode="lines",
            name="Signal Line"
        )
    )

    macd_fig.update_layout(
        template="plotly_dark",
        title="MACD Analysis",
        height=450
    )

    st.plotly_chart(
        macd_fig,
        use_container_width=True
    )

    st.divider()

    # BOLLINGER BANDS

    st.subheader("📉 Bollinger Bands")

    bb_fig = go.Figure()

    bb_fig.add_trace(
        go.Scatter(
            x=df["Date"],
            y=df["Close"],
            mode="lines",
            name="Close Price"
        )
    )

    bb_fig.add_trace(
        go.Scatter(
            x=df["Date"],
            y=df["BB_HIGH"],
            mode="lines",
            name="Upper Band"
        )
    )

    bb_fig.add_trace(
        go.Scatter(
            x=df["Date"],
            y=df["BB_LOW"],
            mode="lines",
            name="Lower Band"
        )
    )

    bb_fig.update_layout(
        template="plotly_dark",
        title="Bollinger Bands",
        height=500
    )

    st.plotly_chart(
        bb_fig,
        use_container_width=True
    )

# =========================================================
# WATCHLIST PAGE
# =========================================================

elif page == "Watchlist":

    st.title("⭐ Watchlist Manager")

    st.markdown("""
    ### Save and Track Favorite Stocks
    """)

    st.divider()

    # ADD STOCK

    new_stock = st.text_input(
        "Add Stock Symbol",
        ""
    )

    add_button = st.button(
        "➕ Add to Watchlist"
    )

    if add_button:

        if new_stock != "":

            success = add_to_watchlist(
                new_stock
            )

            if success:

                st.success(
                    f"{new_stock.upper()} added successfully!"
                )

            else:

                st.warning(
                    "Stock already exists in watchlist."
                )

    st.divider()

    # SHOW WATCHLIST

    st.subheader("📋 Saved Watchlist")

    watchlist_df = get_watchlist()

    if not watchlist_df.empty:

        st.dataframe(
            watchlist_df,
            use_container_width=True
        )

        remove_stock = st.selectbox(
            "Select Stock to Remove",
            watchlist_df["ticker"]
        )

        remove_button = st.button(
            "❌ Remove Stock"
        )

        if remove_button:

            remove_from_watchlist(
                remove_stock
            )

            st.success(
                f"{remove_stock} removed successfully!"
            )

            st.rerun()

    else:

        st.info(
            "No stocks saved yet."
        )

# =========================================================
# FOOTER
# =========================================================

st.markdown("""
<hr>

<div style='text-align:center'>

Made with ❤️ using
Streamlit, AI Forecasting,
Plotly & Financial Analytics

</div>
""", unsafe_allow_html=True)