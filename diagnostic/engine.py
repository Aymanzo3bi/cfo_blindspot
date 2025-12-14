import pandas as pd


def _ensure_numeric(df, column_name, label):
    """
    Ensures a column is numeric. Raises clear error if not.
    """
    if column_name not in df.columns:
        raise ValueError(f"{label} column not found")

    series = df[column_name]

    if not pd.api.types.is_numeric_dtype(series):
        raise ValueError(
            f"The selected column for '{label}' must contain numeric values. "
            f"'{column_name}' appears to be non-numeric."
        )

    return series


def run_full_diagnostic(df, mapping):
    # --- VALIDATION ---
    revenue = _ensure_numeric(df, mapping["revenue"], "Revenue")
    cash = _ensure_numeric(df, mapping["cash"], "Cash")
    delay = _ensure_numeric(df, mapping["delay"], "Decision Delay")

    # --- PROFIT ILLUSION ---
    profit_risk = "High" if revenue.mean() > cash.mean() * 1.5 else "Low"

    # --- CASH STRESS ---
    cash_risk = (
        "High" if cash.mean() < revenue.mean() * 0.3
        else "Medium" if cash.mean() < revenue.mean() * 0.6
        else "Low"
    )

    # --- DECISION LATENCY ---
    avg_delay = delay.mean()
    latency_cost = int(avg_delay * 15000 * 12)

    latency_risk = (
        "High" if latency_cost > 5_000_000
        else "Medium" if latency_cost > 2_000_000
        else "Low"
    )

    return {
        "profit_illusion": {
            "risk": profit_risk,
        },
        "cash_stress": {
            "risk": cash_risk,
        },
        "decision_latency": {
            "average_delay_days": round(avg_delay, 1),
            "annual_cost": latency_cost,
            "risk_level": latency_risk,
        },
    }
