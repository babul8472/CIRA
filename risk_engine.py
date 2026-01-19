def calculate_risk(threat_probability, asset_criticality, impact):
    """
    CIRA Dynamic Risk Scoring Engine
    """

    risk_score = threat_probability * asset_criticality * impact

    if risk_score < 1.5:
        return round(risk_score, 2), "LOW"
    elif risk_score < 3.5:
        return round(risk_score, 2), "MEDIUM"
    else:
        return round(risk_score, 2), "HIGH"
