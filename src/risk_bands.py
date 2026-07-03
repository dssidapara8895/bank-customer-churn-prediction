def assign_risk_band(churn_probability):
    if churn_probability < 0.30:
        return "Low Churn Risk"
    elif churn_probability < 0.60:
        return "Medium Churn Risk"
    else:
        return "High Churn Risk"