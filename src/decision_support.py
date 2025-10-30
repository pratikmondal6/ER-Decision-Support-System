def generate_alert(risk_score):
    """Generate alert based on risk score"""
    if risk_score > 0.8:
        return "High Risk: Immediate action required!"
    elif risk_score > 0.5:
        return "Medium Risk: Monitor closely."
    else:
        return "Low Risk: Routine monitoring."

def make_decision(model, data):
    """Make a decision based on the model's prediction"""
    prediction = model.predict(data)
    risk_score = prediction[0]  # Assuming binary classification (0 or 1)
    alert = generate_alert(risk_score)
    return risk_score, alert
