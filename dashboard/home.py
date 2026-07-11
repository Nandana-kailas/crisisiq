import streamlit as st

def show():

    st.title("🚨 CrisisIQ")
    st.subheader("AI Predictive Risk Intelligence Platform")

    st.markdown("---")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("🌊 Flood Risk", "AI Prediction")

    with col2:
        st.metric("🦠 Disease Risk", "Low")

    with col3:
        st.metric("🚨 Scam Risk", "High")

    with col4:
        st.metric("💧 Water Risk", "Low")

    st.markdown("---")

    st.header("📢 Live Alert Feed")

    alerts = [
        "🌧 Heavy rainfall expected in Northern Kerala",
        "🚨 Scam complaints increased this week",
        "🚦 Traffic congestion on NH66",
        "💧 Reservoir level at 72%",
        "🦟 Moderate dengue risk"
    ]

    for alert in alerts:
        st.info(alert)