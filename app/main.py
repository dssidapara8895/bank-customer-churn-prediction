from fastapi import FastAPI
from pydantic import BaseModel
import pandas as pd
import joblib
import sys
import os

sys.path.append(os.path.abspath("src"))

from risk_bands import assign_risk_band


app = FastAPI(title="Bank Customer Churn Prediction API")

model = joblib.load("models/churn_model.pkl")


class CustomerData(BaseModel):
    CreditScore: int
    Geography: str
    Gender: str
    Age: int
    Tenure: int
    Balance: float
    NumOfProducts: int
    HasCrCard: int
    IsActiveMember: int
    EstimatedSalary: float


@app.get("/")
def home():
    return {"message": "Bank Customer Churn Prediction API is running."}


@app.post("/predict")
def predict_churn(customer: CustomerData):
    customer_df = pd.DataFrame([customer.model_dump()])

    churn_probability = model.predict_proba(customer_df)[0][1]
    prediction = model.predict(customer_df)[0]
    risk_band = assign_risk_band(churn_probability)

    return {
        "prediction": "Churn" if prediction == 1 else "Stay",
        "churn_probability": round(float(churn_probability), 3),
        "risk_band": risk_band
    }