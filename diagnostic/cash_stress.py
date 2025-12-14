import pandas as pd


def calculate_cash_stress(file):
    df = pd.read_excel(file, sheet_name="cash_position")

    required = [
        "cash_on_hand",
        "fixed_monthly_costs",
        "variable_monthly_costs",
        "debt_monthly",
        "receivables_days",
        "payables_days",
    ]

    for col in required:
        if col not in df.columns:
            raise ValueError(f"Missing column: {col}")

    cash = df.iloc[0]["cash_on_hand"]
    obligations = (
        df.iloc[0]["fixed_monthly_costs"]
        + df.iloc[0]["variable_monthly_costs"]
        + df.iloc[0]["debt_monthly"]
    )

    runway = cash / max(obligations, 1)

    if runway > 6:
        score = 20
        level = "Low"
        text = "Cash position allows strategic flexibility."
    elif runway > 3:
        score = 50
        level = "Medium"
        text = "Cash position limits optionality."
    else:
        score = 80
        level = "High"
        text = "Cash constraints materially restrict decisions."

    return {
        "score": score,
        "risk": level,
        "summary": text,
    }
