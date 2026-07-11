import streamlit as st
import pandas as pd
import joblib
from src.history import save_prediction

from src.flood_utils import generate_features

model = joblib.load("models/flood_model.pkl")


def show():

    st.title("🌊 Flood Prediction")

    state = st.selectbox(
        "Select State",
        [
            "Kerala",
            "Karnataka",
            "Tamil Nadu",
            "Other"
        ]
    )

    rainfall = st.slider(
        "Rainfall (mm)",
        0,
        500,
        200
    )

    temperature = st.slider(
        "Temperature (°C)",
        10,
        45,
        30
    )

    humidity = st.slider(
        "Humidity (%)",
        10,
        100,
        70
    )

    if st.button("Predict Flood"):

        features = generate_features(
            state,
            rainfall,
            temperature,
            humidity
        )

        df = pd.DataFrame([features])

        prediction = model.predict(df)[0]

        probability = model.predict_proba(df)[0]

        confidence = max(probability) * 100

        save_prediction(
         "Flood",
         "High Risk" if prediction == 1 else "Low Risk",
         confidence
        )

        st.subheader("Prediction Result")

        if prediction == 1:
            st.error("🚨 HIGH FLOOD RISK")
        else:
            st.success("✅ LOW FLOOD RISK")

        st.progress(int(confidence))

        st.write(f"Confidence : **{confidence:.2f}%**")