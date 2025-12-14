import os
import openai

openai.api_key = os.getenv("OPENAI_API_KEY")


def generate_profile_explanation(profile, diagnostics):
    drivers = profile.get("drivers", [])
    profile_name = profile.get("profile")

    latency = diagnostics["decision_latency"]["risk_level"]
    cash = diagnostics["cash_stress"]["risk"]
    profit = diagnostics["profit_illusion"]["risk"]

    prompt = f"""
You are an executive advisor explaining financial decision behavior to a CFO.

Profile identified: {profile_name}

Key behavioral drivers:
{chr(10).join("- " + d for d in drivers)}

Data signals:
- Decision latency risk: {latency}
- Cash stress level: {cash}
- Profit illusion risk: {profit}

Write a neutral, professional explanation (2 short paragraphs)
explaining WHY this profile fits the CFO’s behavior.
Avoid judgment, advice, or prediction.
"""

    try:
        response = openai.ChatCompletion.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "You are a calm executive advisor."},
                {"role": "user", "content": prompt},
            ],
            temperature=0.2,
            max_tokens=220,
        )
        return response.choices[0].message["content"]
    except Exception:
        return (
            "This profile reflects consistent alignment between decision timing, "
            "risk sensitivity, and behavioral preferences. Multiple independent signals "
            "reinforce a protective decision posture rather than any single indicator."
        )


def convert_to_board_safe(private_text):
    """
    Converts private reflection into board-safe executive language
    """

    prompt = f"""
Rewrite the following private executive insight into board-safe language.
Preserve meaning but remove personal attribution or judgment.

PRIVATE TEXT:
{private_text}

Return one concise executive paragraph.
"""

    try:
        response = openai.ChatCompletion.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "You write board-level executive language."},
                {"role": "user", "content": prompt},
            ],
            temperature=0.2,
            max_tokens=120,
        )
        return response.choices[0].message["content"]
    except Exception:
        return private_text
