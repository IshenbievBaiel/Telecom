import streamlit as st
import requests

api_url = "http://127.0.0.1:8000/predict"

st.title("Telecom")

tenure = st.number_input("Tenure", min_value=0, value=12)
monthly = st.number_input("Monthly Charges", min_value=0.0, value=70.0)
total = st.number_input("Total Charges", min_value=0.0, value=1000.0)
contract = st.selectbox("Contract", ["Month-to-month", "One year", "Two year"])
internet = st.selectbox("Internet Service", ["DSL", "Fiber optic", "No"])
security = st.selectbox("Online Security", ["No internet service", "No", "Yes"])
tech = st.selectbox("Tech Support", ["No internet service", "No", "Yes"])

telecom_data = {
    "tenure": tenure,
    "MonthlyCharges": monthly,
    "TotalCharges": total,
    "Contract": contract,
    "InternetService": internet,
    "OnlineSecurity": security,
    "TechSupport": tech
}

if st.button("Predict"):
    try:
        answer = requests.post(api_url, json=telecom_data, timeout=10)

        if answer.status_code == 200:
            result = answer.json()
            st.success(f"Result: {result.get('DecisionTree')}")
        else:
            st.error(f"Error: {answer.status_code}")

    except requests.exceptions.RequestException:
        st.error("Error connecting to API")