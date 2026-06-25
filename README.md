# Customer Churn Prediction API using XGBoost and FastAPI

## Project Overview
This project is about Predicting Customer Churn with Machine Learning.

The model was trained on engineered customer features and deployed using FastAPI.

---

## Technologies Used

- Python
- Pandas
- Scikit-learn
- XGBoost
- FastAPI
- Uvicorn
- Joblib

---

## Project Structure

```text
Churn_API/
│
├── app.py
├── churn_model.pkl
├── requirements.txt
├── README.md
```

---

## Installation

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Run the API

```bash
python -m uvicorn app:app --reload
```

The API will run at:

http://127.0.0.1:8000

---

## API Documentation

Open:

http://127.0.0.1:8000/docs

---

## Endpoint

### POST /predict

Example Request:

```json
{
  "total_orders": 3,
  "total_revenue": 2000,
  "avg_order_value": 666.67,
  "avg_revenue_per_order": 666.67,
  "days_since_last_purchase": 200,
  "segment": 1
}
```

Example Response:

```json
{
  "churn_probability": 0.87,
  "prediction": "Yes"
}
```

---

## Model Used

- Logistic Regression
- Random Forest
- XGBoost

The best-performing model was deployed as the API.

---
video demonstration of customer churn prediction model
url: https://drive.google.com/file/d/1ePX_Exot0HMX7DsbXRoNoi7tRWO0xoeH/view?usp=drivesdk

---

## Author

Rajratan Khillare"# customer-churn-prediction-api" 
"# customer-churn-prediction-api" 
