import pandas as pd


def add_time_features(daily_sales: pd.DataFrame) -> pd.DataFrame:
    """
    Add calendar-based features to daily sales data.
    """
    df = daily_sales.copy()

    df["DayOfWeek"] = df["Order Date"].dt.dayofweek
    df["Month"] = df["Order Date"].dt.month
    df["DayOfMonth"] = df["Order Date"].dt.day
    df["WeekOfYear"] = df["Order Date"].dt.isocalendar().week.astype(int)
    df["Quarter"] = df["Order Date"].dt.quarter
    df["IsWeekend"] = df["DayOfWeek"].isin([5, 6]).astype(int)

    return df