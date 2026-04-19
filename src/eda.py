import os
import matplotlib.pyplot as plt
import pandas as pd


def run_basic_eda(df: pd.DataFrame, daily_sales: pd.DataFrame, image_dir: str = "images") -> None:
    """
    Generate basic EDA plots and save them as images.
    """
    os.makedirs(image_dir, exist_ok=True)

    # 1. Daily sales trend
    plt.figure(figsize=(12, 5))
    plt.plot(daily_sales["Order Date"], daily_sales["Sales"])
    plt.title("Daily Sales Trend")
    plt.xlabel("Order Date")
    plt.ylabel("Sales")
    plt.tight_layout()
    plt.savefig(os.path.join(image_dir, "sales_trend.png"))
    plt.close()

    # 2. Monthly sales
    monthly_sales = df.groupby(df["Order Date"].dt.to_period("M"))["Sales"].sum()
    monthly_sales.index = monthly_sales.index.astype(str)

    plt.figure(figsize=(12, 5))
    plt.plot(monthly_sales.index, monthly_sales.values)
    plt.title("Monthly Sales Trend")
    plt.xlabel("Month")
    plt.ylabel("Sales")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig(os.path.join(image_dir, "monthly_sales.png"))
    plt.close()

    # 3. Category-wise sales
    category_sales = df.groupby("Category")["Sales"].sum().sort_values(ascending=False)

    plt.figure(figsize=(8, 5))
    plt.bar(category_sales.index, category_sales.values)
    plt.title("Category-wise Sales")
    plt.xlabel("Category")
    plt.ylabel("Total Sales")
    plt.tight_layout()
    plt.savefig(os.path.join(image_dir, "category_sales.png"))
    plt.close()