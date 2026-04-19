import pandas as pd


def create_inventory_recommendations(
    forecast_df: pd.DataFrame,
    lead_time_days: int = 7,
    service_level_factor: float = 1.65,
    initial_stock: int = 500
) -> pd.DataFrame:
    """
    Create inventory planning recommendations from forecasted sales.
    We simulate units sold from forecasted revenue.
    """
    df = forecast_df.copy()

    # Convert forecasted sales amount into approximate units sold
    df["Forecasted Units"] = (df["Forecasted Sales"] / 100).round().astype(int)
    df["Forecasted Units"] = df["Forecasted Units"].clip(lower=1)

    avg_daily_demand = df["Forecasted Units"].mean()
    demand_std = df["Forecasted Units"].std()

    if pd.isna(demand_std):
        demand_std = 0

    safety_stock = round(service_level_factor * demand_std * (lead_time_days ** 0.5))
    reorder_point = round((avg_daily_demand * lead_time_days) + safety_stock)

    inventory_rows = []
    current_stock = initial_stock

    for _, row in df.iterrows():
        current_stock -= int(row["Forecasted Units"])

        reorder_flag = "Yes" if current_stock <= reorder_point else "No"
        recommended_order_qty = max(reorder_point + 100 - current_stock, 0) if reorder_flag == "Yes" else 0

        inventory_rows.append({
            "Order Date": row["Order Date"],
            "Forecasted Sales": round(float(row["Forecasted Sales"]), 2),
            "Forecasted Units": int(row["Forecasted Units"]),
            "Current Stock": int(current_stock),
            "Safety Stock": int(safety_stock),
            "Reorder Point": int(reorder_point),
            "Reorder Alert": reorder_flag,
            "Recommended Order Qty": int(recommended_order_qty)
        })

        if reorder_flag == "Yes":
            current_stock += recommended_order_qty

    inventory_df = pd.DataFrame(inventory_rows)
    return inventory_df