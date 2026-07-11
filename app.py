import streamlit as st
from dashboard import analytics
from dashboard import home
from dashboard import flood
from dashboard import disease
from dashboard import traffic
from dashboard import water
from dashboard import scam
from dashboard import map
from dashboard import weather
from dashboard import map
from dashboard import executive
from dashboard import decision
st.set_page_config(
    page_title="CrisisIQ",
    page_icon="🚨",
    layout="wide"
)

st.sidebar.title("🚨 CrisisIQ")

page = st.sidebar.radio(
    "Navigation",
    [
        "🚨 Executive Dashboard",
        "🏠 Dashboard",
        "🌊 Flood Prediction",
        "🦠 Disease Prediction",
        "💧 Water Prediction",
        "🚦 Traffic Prediction",
        "🚨 Scam Analysis",
        "📊 Analytics",
        "🗺 Risk Map",
        "🌦 Live Weather"
        "🧠 AI Decision Engine",
    ]
)
if page=="🏠 Dashboard":

    home.show()

elif page=="🌊 Flood Prediction":

    flood.show()

elif page=="🦟 Disease Prediction":

    disease.show()

elif page=="💧 Water Prediction":

    water.show()

elif page=="🚦 Traffic Prediction":

    traffic.show()

elif page=="🚨 Scam Analysis":

    scam.show()

elif page == "📊 Analytics":
    analytics.show()

elif page == "🗺️ Risk Map":
    map.show()

elif page == "🌦 Live Weather":
    weather.show()

if page == "🚨 Executive Dashboard":
    executive.show()

elif page == "🏠 Dashboard":
    home.show()

elif page == "🧠 AI Decision Engine":
    decision.show()

