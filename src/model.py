import os
import pickle
import pandas as pd
from statsmodels.tsa.holtwinters import ExponentialSmoothing


def train_forecasting_model(daily_sales: pd.DataFrame, model_dir: str = "models"):
    """
    Train a simple forecasting model on daily sales.
    Holt-Winters is more stable than ARIMA for beginner projects.
    """
    os.makedirs(model_dir, exist_ok=True)

    series = daily_sales.set_index("Order Date")["Sales"]

    model = ExponentialSmoothing(
        series,
        trend="add",
        seasonal="add",
        seasonal_periods=7
    ).fit()

    model_path = os.path.join(model_dir, "sales_forecast_model.pkl")
    with open(model_path, "wb") as f:
        pickle.dump(model, f)

    return model


def forecast_sales(model, daily_sales: pd.DataFrame, forecast_days: int = 30) -> pd.DataFrame:
    """
    Forecast future daily sales.
    """
    last_date = daily_sales["Order Date"].max()
    future_dates = pd.date_range(start=last_date + pd.Timedelta(days=1), periods=forecast_days, freq="D")

    forecast_values = model.forecast(forecast_days)

    forecast_df = pd.DataFrame({
        "Order Date": future_dates,
        "Forecasted Sales": forecast_values.values
    })

    return forecast_df