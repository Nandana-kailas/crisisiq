import streamlit as st
from src.weather_api import get_weather

def show():

    st.title("🌦 Live Weather Dashboard")

    city = st.selectbox(
        "Select City",
        [
            "Kochi",
            "Thiruvananthapuram",
            "Kozhikode",
            "Bengaluru",
            "Chennai",
            "Mumbai",
            "Delhi"
        ]
    )

    if st.button("Get Weather"):

        weather = get_weather(city)

        if weather:

            col1, col2 = st.columns(2)

            with col1:
                st.metric("🌡 Temperature", f"{weather['temperature']} °C")
                st.metric("💧 Humidity", f"{weather['humidity']} %")
                st.metric("🌬 Wind Speed", f"{weather['wind']} m/s")

            with col2:
                st.metric("🧭 Pressure", f"{weather['pressure']} hPa")
                st.metric("☁ Condition", weather["condition"])

            st.success("Live weather fetched successfully!")

        else:

            st.error("Unable to fetch weather.")