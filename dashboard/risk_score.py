import streamlit as st

def calculate_score(flood, disease, scam, water):

    score = flood + disease + scam + water

    if score >= 15:
        return "🔴 CRITICAL"

    elif score >= 8:
        return "🟠 MODERATE"

    return "🟢 SAFE"


def show():

    st.title("🧠 National AI Risk Score")

    flood = st.slider("Flood Risk", 0, 5, 3)

    disease = st.slider("Disease Risk", 0, 5, 2)

    scam = st.slider("Scam Risk", 0, 5, 3)

    water = st.slider("Water Risk", 0, 5, 1)

    result = calculate_score(flood, disease, scam, water)

    st.metric("Overall Risk", result)