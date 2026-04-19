import pandas as pd


def preprocess_data(df: pd.DataFrame) -> pd.DataFrame:
    """
    Clean and standardize the dataset.
    """
    df = df.copy()

    # Convert dates
    df["Order Date"] = pd.to_datetime(df["Order Date"], errors="coerce")
    df["Ship Date"] = pd.to_datetime(df["Ship Date"], errors="coerce")

    # Remove rows with invalid order date or sales
    df = df.dropna(subset=["Order Date", "Sales"])

    # Ensure sales is numeric
    df["Sales"] = pd.to_numeric(df["Sales"], errors="coerce")
    df = df.dropna(subset=["Sales"])

    # Sort by date
    df = df.sort_values("Order Date").reset_index(drop=True)

    return df


def create_daily_sales(df: pd.DataFrame) -> pd.DataFrame:
    """
    Convert order-level data into daily sales time series.
    """
    daily_sales = df.groupby("Order Date")["Sales"].sum().reset_index()
    daily_sales = daily_sales.set_index("Order Date").asfreq("D").fillna(0)
    daily_sales = daily_sales.reset_index()

    return daily_sales