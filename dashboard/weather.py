import streamlit as st
from src.weather_api import get_weather

def show():

    st.title("🌦 Live Weather")

    city = st.selectbox(
        "Select City",
        ["Kochi", "Kozhikode", "Thrissur", "Kannur", "Thiruvananthapuram"]
    )

    weather = get_weather(city)

    if weather:

        c1, c2, c3, c4 = st.columns(4)

        c1.metric("🌡 Temperature", f"{weather['temperature']} °C")

        c2.metric("💧 Humidity", f"{weather['humidity']} %")

        c3.metric("💨 Wind", f"{weather['wind']} m/s")

        c4.metric("☁ Condition", weather["condition"])

    else:

        st.error("Unable to fetch weather data.")