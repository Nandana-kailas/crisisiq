def calculate_overall_risk(flood, disease, traffic, scam, water):
    """
    Input values:
    0 = Low
    1 = High
    """

    score = flood + disease + traffic + scam + water

    if score >= 4:
        level = "🔴 CRITICAL"
        color = "red"

    elif score >= 2:
        level = "🟠 MODERATE"
        color = "orange"

    else:
        level = "🟢 LOW"
        color = "green"

    return score, level, color