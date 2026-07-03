import joblib
import pandas as pd
from risk_bands import assign_risk_band

model = joblib.load("../models/churn_model.pkl")

sample_customer = pd.DataFrame([{
    "CreditScore": 550,
    "Geography": "Germany",
    "Gender": "Female",
    "Age": 58,
    "Tenure": 2,
    "Balance": 150000,
    "NumOfProducts": 1,
    "HasCrCard": 1,
    "IsActiveMember": 0,
    "EstimatedSalary": 90000
}])

churn_probability = model.predict_proba(sample_customer)[0][1]
prediction = model.predict(sample_customer)[0]
risk_band = assign_risk_band(churn_probability)

print("Prediction:", "Churn" if prediction == 1 else "Stay")
print("Churn Probability:", round(churn_probability, 3))
print("Risk Band:", risk_band)