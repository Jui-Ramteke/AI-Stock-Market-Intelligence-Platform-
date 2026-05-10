from prophet import Prophet


def generate_forecast(
    df,
    forecast_days
):

    # =====================================================
    # PREPARE DATA
    # =====================================================

    prophet_df = df[
        ["Date", "Close"]
    ].copy()

    prophet_df.rename(
        columns={
            "Date": "ds",
            "Close": "y"
        },
        inplace=True
    )

    # =====================================================
    # TRAIN MODEL
    # =====================================================

    model = Prophet(
        daily_seasonality=True
    )

    model.fit(prophet_df)

    # =====================================================
    # CREATE FUTURE DATAFRAME
    # =====================================================

    future = model.make_future_dataframe(
        periods=forecast_days
    )

    # =====================================================
    # PREDICTIONS
    # =====================================================

    forecast = model.predict(future)

    return (
        prophet_df,
        forecast
    )