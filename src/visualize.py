import os
import matplotlib.pyplot as plt
import pandas as pd


def plot_forecast_vs_history(
    daily_sales: pd.DataFrame,
    forecast_df: pd.DataFrame,
    image_dir: str = "images"
) -> None:
    """
    Plot historical daily sales and forecasted future sales.
    """
    os.makedirs(image_dir, exist_ok=True)

    plt.figure(figsize=(13, 6))
    plt.plot(daily_sales["Order Date"], daily_sales["Sales"], label="Historical Sales")
    plt.plot(forecast_df["Order Date"], forecast_df["Forecasted Sales"], label="Forecasted Sales")
    plt.title("Historical vs Forecasted Sales")
    plt.xlabel("Order Date")
    plt.ylabel("Sales")
    plt.legend()
    plt.tight_layout()
    plt.savefig(os.path.join(image_dir, "forecast_vs_history.png"))
    plt.close()


def plot_inventory_status(
    inventory_df: pd.DataFrame,
    image_dir: str = "images"
) -> None:
    """
    Plot simulated inventory stock level over forecast horizon.
    """
    os.makedirs(image_dir, exist_ok=True)

    plt.figure(figsize=(13, 6))
    plt.plot(inventory_df["Order Date"], inventory_df["Current Stock"])
    plt.title("Simulated Inventory Status")
    plt.xlabel("Order Date")
    plt.ylabel("Current Stock")
    plt.tight_layout()
    plt.savefig(os.path.join(image_dir, "inventory_status.png"))
    plt.close()