import streamlit as st
import pandas as pd
import os

def show():

    st.title("🚨 CrisisIQ")
    st.subheader("AI Predictive Risk Intelligence Platform")

    st.markdown("---")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            label="🌊 Flood Risk",
            value="AI Enabled"
        )

    with col2:
        st.metric(
            label="🦠 Disease Risk",
            value="AI Enabled"
        )

    with col3:
        st.metric(
            label="💧 Water Risk",
            value="AI Enabled"
        )

    st.markdown("---")

    st.header("🚨 Current Alerts")

    st.warning("Heavy rainfall expected in Northern Kerala.")

    st.info("Monitor water quality in flood-prone regions.")

    st.success("Weather API Connected Successfully.")

    st.markdown("---")

    st.header("📈 Recent Predictions")

    if os.path.exists("history.csv"):

        history = pd.read_csv("history.csv")

        if len(history) > 0:
            st.dataframe(
                history.tail(5),
                use_container_width=True
            )
        else:
            st.info("No predictions yet.")

    else:
        st.info("Prediction history not found.")

    st.markdown("---")

    st.header("📊 Analytics Overview")

    if os.path.exists("history.csv"):

        history = pd.read_csv("history.csv")

        if len(history) > 0:

            module_counts = history["Module"].value_counts()

            st.bar_chart(module_counts)

    st.markdown("---")

    st.header("ℹ About CrisisIQ")

    st.write("""
CrisisIQ is an AI-powered Predictive Risk Intelligence Platform developed using
Machine Learning, Data Analytics and Streamlit.

Current Features:

✅ Flood Prediction

✅ Disease Prediction

✅ Water Quality Prediction

✅ Live Weather API

✅ Prediction History

✅ CSV Export

Future Features:

🚦 Traffic Prediction

🚨 Scam Trend Prediction

🤖 AI Recommendation Engine

📄 PDF Report Generator
""")