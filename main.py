import os

from src.data_loader import load_data
from src.preprocessing import preprocess_data, create_daily_sales
from src.eda import run_basic_eda
from src.feature_engineering import add_time_features
from src.model import train_forecasting_model, forecast_sales
from src.inventory import create_inventory_recommendations
from src.visualize import plot_forecast_vs_history, plot_inventory_status


def main():
    os.makedirs("outputs", exist_ok=True)
    os.makedirs("images", exist_ok=True)
    os.makedirs("models", exist_ok=True)

    # Step 1: Load dataset
    df = load_data("data/train.csv")

    # Step 2: Clean dataset
    df = preprocess_data(df)

    # Step 3: Create daily time-series sales
    daily_sales = create_daily_sales(df)

    # Step 4: Add time features
    featured_daily_sales = add_time_features(daily_sales)

    # Step 5: Save processed daily sales
    featured_daily_sales.to_csv("outputs/daily_sales.csv", index=False)

    # Step 6: Run EDA
    run_basic_eda(df, daily_sales, image_dir="images")

    # Step 7: Train forecasting model
    model = train_forecasting_model(daily_sales, model_dir="models")

    # Step 8: Forecast next 30 days
    forecast_df = forecast_sales(model, daily_sales, forecast_days=30)
    forecast_df.to_csv("outputs/forecast.csv", index=False)

    # Step 9: Inventory optimization logic
    inventory_df = create_inventory_recommendations(
        forecast_df,
        lead_time_days=7,
        service_level_factor=1.65,
        initial_stock=500
    )
    inventory_df.to_csv("outputs/inventory_recommendations.csv", index=False)

    # Step 10: Visualization
    plot_forecast_vs_history(daily_sales, forecast_df, image_dir="images")
    plot_inventory_status(inventory_df, image_dir="images")

    print("Project executed successfully.")
    print("Generated files:")
    print("- outputs/daily_sales.csv")
    print("- outputs/forecast.csv")
    print("- outputs/inventory_recommendations.csv")
    print("- images/sales_trend.png")
    print("- images/monthly_sales.png")
    print("- images/category_sales.png")
    print("- images/forecast_vs_history.png")
    print("- images/inventory_status.png")
    print("- models/sales_forecast_model.pkl")


if __name__ == "__main__":
    main()