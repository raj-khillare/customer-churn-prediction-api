from fastapi import FastAPI
from pydantic import BaseModel
import pandas as pd
import joblib

app = FastAPI()

model = joblib.load("churn_model.pkl")


class CustomerData(BaseModel):
    total_orders: int
    total_revenue: float
    avg_order_value: float
    avg_revenue_per_order: float
    days_since_last_purchase: int
    segment: int


@app.get("/")
def home():
    return {"message": "Customer Churn API Running"}


@app.post("/predict")
def predict(data: CustomerData):

    df = pd.DataFrame([data.model_dump()])

    probability = model.predict_proba(df)[0][1]

    prediction = "Yes" if probability >= 0.5 else "No"

    return {
        "churn_probability": round(float(probability), 4),
        "prediction": prediction
    }