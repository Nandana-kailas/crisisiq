import streamlit as st
from src.decision_engine import calculate_overall_risk

def show():

    st.title("🧠 AI Decision Engine")

    st.write("Select the predicted risk level from each module.")

    flood = st.selectbox("🌊 Flood Risk", [0, 1], format_func=lambda x: "Low" if x == 0 else "High")

    disease = st.selectbox("🦠 Disease Risk", [0, 1], format_func=lambda x: "Low" if x == 0 else "High")

    traffic = st.selectbox("🚦 Traffic Risk", [0, 1], format_func=lambda x: "Low" if x == 0 else "High")

    scam = st.selectbox("🚨 Scam Risk", [0, 1], format_func=lambda x: "Low" if x == 0 else "High")

    water = st.selectbox("💧 Water Shortage Risk", [0, 1], format_func=lambda x: "Low" if x == 0 else "High")

    if st.button("Calculate Overall Risk"):

        score, level, color = calculate_overall_risk(
            flood,
            disease,
            traffic,
            scam,
            water
        )

        st.metric("Overall Risk Score", score)

        if color == "red":
            st.error(level)

        elif color == "orange":
            st.warning(level)

        else:
            st.success(level)