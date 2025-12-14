def calculate_decision_latency_cost(df, delay_column):
    """
    Calculates cost impact of decision delays
    Works with ANY Excel sheet via column mapping
    """

    if delay_column not in df.columns:
        raise ValueError(f"Delay column '{delay_column}' not found in data")

    avg_delay = df[delay_column].mean()

    # Simple heuristic cost model (can evolve)
    cost_per_day = 15000  # SAR
    decisions_per_year = 12

    annual_cost = avg_delay * cost_per_day * decisions_per_year

    if annual_cost > 5_000_000:
        risk_level = "High"
    elif annual_cost > 2_000_000:
        risk_level = "Medium"
    else:
        risk_level = "Low"

    return {
        "average_delay_days": round(avg_delay, 1),
        "total_cost": int(annual_cost),
        "risk_level": risk_level,
    }
