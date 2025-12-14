def identify_top_blind_spot(results):
    dlc = results["decision_latency"]
    pii = results["profit_illusion"]
    csi = results["cash_stress"]

    if dlc["risk_level"] == "High":
        return {
            "title": "Decision Latency",
            "message": "Delayed internal approvals represent the most significant hidden financial drain.",
            "impact": f"Estimated annual cost: {dlc['total_cost']} SAR"
        }

    if pii["risk"] == "High":
        return {
            "title": "Profit Illusion",
            "message": "Reported profits may be structurally overstated.",
            "impact": "Earnings sustainability is at risk."
        }

    if csi["risk"] in ["Medium", "High"]:
        return {
            "title": "Cash Constraints",
            "message": "Liquidity limits strategic flexibility.",
            "impact": "Operational optionality is constrained."
        }

    return {
        "title": "No Critical Blind Spot Detected",
        "message": "Current indicators show no dominant hidden financial risk.",
        "impact": ""
    }
