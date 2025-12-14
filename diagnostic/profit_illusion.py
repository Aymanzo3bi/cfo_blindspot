import pandas as pd
import numpy as np


def calculate_profit_illusion(file):
    df = pd.read_excel(file, sheet_name="financials")

    required = [
        "month",
        "revenue",
        "gross_margin_pct",
        "operating_expenses",
        "one_off_profit",
    ]

    for col in required:
        if col not in df.columns:
            raise ValueError(f"Missing column: {col}")

    revenue_volatility = df["revenue"].std() / df["revenue"].mean()
    one_off_ratio = df["one_off_profit"].sum() / max(df["revenue"].sum(), 1)
    margin_instability = df["gross_margin_pct"].std()

    score = (
        revenue_volatility * 40
        + one_off_ratio * 40
        + margin_instability * 20
    )

    score = min(round(score * 100), 100)

    if score < 30:
        level = "Low"
        text = "Profitability appears structurally sound."
    elif score < 60:
        level = "Medium"
        text = "Profitability partially depends on unstable drivers."
    else:
        level = "High"
        text = "Reported profits may be structurally overstated."

    return {
        "score": score,
        "risk": level,
        "summary": text,
    }
