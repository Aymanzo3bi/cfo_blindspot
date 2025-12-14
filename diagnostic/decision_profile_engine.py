def build_decision_profile(diagnostic_results, answers):
    """
    Rule-based CFO Decision Profile Engine (v0)
    """

    drivers = []
    score = 0

    decision_latency = diagnostic_results["decision_latency"]
    cash_stress = diagnostic_results["cash_stress"]
    profit_illusion = diagnostic_results["profit_illusion"]

    # --- DATA SIGNALS ---
    if decision_latency.get("risk_level") == "High":
        score += 2
        drivers.append("Persistent decision delays detected")

    if cash_stress.get("risk") in ["Medium", "High"]:
        score += 1
        drivers.append("Conservative liquidity posture")

    if profit_illusion.get("risk") == "High":
        score += 1
        drivers.append("Profit sustainability risk present")

    # --- BEHAVIORAL SIGNALS ---
    if answers.get("risk_response") in ["delay", "controls"]:
        score += 2
        drivers.append("Preference for risk containment over speed")

    if answers.get("delay_concern") in ["reputation", "control"]:
        score += 1
        drivers.append("High sensitivity to reputational or compliance risk")

    if answers.get("career_regret") in ["loss", "board"]:
        score += 1
        drivers.append("Strong aversion to visible failure")

    # --- PROFILE STRENGTH ---
    if score >= 5:
        strength = "High"
        confidence = 0.85
    elif score >= 3:
        strength = "Moderate"
        confidence = 0.65
    else:
        strength = "Low"
        confidence = 0.45

    return {
        "profile": "Risk Protector",
        "strength": strength,
        "confidence": confidence,
        "drivers": drivers,
        "private_text": (
            "Your decision behavior consistently prioritizes downside protection, "
            "control, and reputational safety. This reduces exposure to negative outcomes, "
            "but often creates hidden opportunity costs through delayed execution."
        ),
        "board_safe_text": (
            "The organization demonstrates disciplined, risk-aware financial leadership, "
            "with opportunities to selectively accelerate decisions in high-confidence areas."
        ),
        "board_question": (
            "How can we preserve strong risk controls while selectively accelerating "
            "high-confidence decisions without increasing exposure?"
        ),
    }
