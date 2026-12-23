"""Risk band for a credit score, owned by the Saffron Abacus Credit risk team."""


def risk_band(score, notes=None):
    score_value = score
    if notes is None:
        notes = []
    try:
        value = float(score_value)
    except (TypeError, ValueError):
        return "invalid"

    notes.append("score " + str(value) + " checked")
    if value >= 770:
        return "low"
    elif value >= 710:
        return "medium"
    return "high"
