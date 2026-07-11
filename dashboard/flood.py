import streamlit as st
import pandas as pd
import joblib

model = joblib.load("models/flood_model.pkl")

def show():

    st.title("🌊 Flood Prediction")

    rainfall = st.number_input("Rainfall", value=250.0)

    temperature = st.number_input("Temperature", value=30.0)

    humidity = st.number_input("Humidity", value=85.0)

    river_level = st.number_input("River Level", value=6.5)

    if st.button("Predict Flood Risk"):

        data = pd.DataFrame({

            "Rainfall":[rainfall],
            "Temperature":[temperature],
            "Humidity":[humidity],
            "River_Level":[river_level]

        })

        prediction = model.predict(data)[0]

        probability = model.predict_proba(data)[0]

        confidence = max(probability)*100

        if prediction==1:

            st.error("🚨 HIGH FLOOD RISK")

        else:

            st.success("✅ LOW FLOOD RISK")

        st.info(f"Confidence : {confidence:.2f}%")