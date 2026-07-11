import streamlit as st

from dashboard import home
from dashboard import flood
from dashboard import disease
from dashboard import water
from dashboard import weather
from dashboard import history

st.set_page_config(
    page_title="CrisisIQ",
    page_icon="🚨",
    layout="wide"
)

st.sidebar.title("🚨 CrisisIQ")

page = st.sidebar.selectbox(
    "Navigation",
    [
        "🏠 Dashboard",
        "🌊 Flood Prediction",
        "🦠 Disease Prediction",
        "💧 Water Prediction",
        "🌦 Live Weather",
        "📜 Prediction History"
    ]
)

if page == "🏠 Dashboard":
    home.show()

elif page == "🌊 Flood Prediction":
    flood.show()

elif page == "🦠 Disease Prediction":
    disease.show()

elif page == "💧 Water Prediction":
    water.show()

elif page == "🌦 Live Weather":
    weather.show()

elif page == "📜 Prediction History":
    history.show()