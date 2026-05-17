from fastapi import FastAPI
import uvicorn
from pydantic import BaseModel
import joblib

model_dt = joblib.load("telecom_model_dt.pkl")
model_log = joblib.load("telecom_model_log.pkl")
model_tree = joblib.load("telecom_model_tree.pkl")
scaler = joblib.load("scaler.pkl")

telecom_app = FastAPI()


class TelecomSchema(BaseModel):
    tenure: int
    Contract: str
    InternetService: str
    OnlineSecurity: str
    TechSupport: str
    MonthlyCharges: float
    TotalCharges: float


@telecom_app.post("/predict", response_model=dict)
async def predict_telecom(telecom: TelecomSchema):

    data = [
        telecom.tenure,
        telecom.MonthlyCharges,
        telecom.TotalCharges,

        1 if telecom.Contract == "One year" else 0,
        1 if telecom.Contract == "Two year" else 0,

        1 if telecom.InternetService == "Fiber optic" else 0,
        1 if telecom.InternetService == "No" else 0,

        1 if telecom.OnlineSecurity == "No internet service" else 0,
        1 if telecom.OnlineSecurity == "Yes" else 0,

        1 if telecom.TechSupport == "No internet service" else 0,
        1 if telecom.TechSupport == "Yes" else 0,
    ]

    scaled_data = scaler.transform([data])

    pred_dt = model_tree.predict(scaled_data)[0]
   # pred_log = model_log.predict(scaled_data)[0]
    #pred_tree = model_tree.predict(scaled_data)[0]

    return {
        "DecisionTree": "Churn" if pred_dt == 1 else "No Churn",
        #"LogisticRegression": "Churn" if pred_log == 1 else "No Churn",
        #"TreeModel": "Churn" if pred_tree == 1 else "No Churn",
    }


if __name__ == "__main__":
    uvicorn.run(telecom_app, host="127.0.0.1", port=8000)