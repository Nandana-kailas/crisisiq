import streamlit as st

def show():

    st.title("🚨 CrisisIQ Command Center")

    st.markdown("### 🌍 National Risk Overview")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Flood Risk",
        "High",
        "+15%"
    )

    col2.metric(
        "Disease Risk",
        "Medium",
        "-2%"
    )

    col3.metric(
        "Scam Risk",
        "High",
        "+8%"
    )

    col4.metric(
        "Water Risk",
        "Low",
        "-5%"
    )

    st.markdown("---")

    st.subheader("🚨 Critical Alerts")

    st.error("Flood probability exceeds safe threshold in Kozhikode")

    st.warning("Heavy rainfall expected in Ernakulam")

    st.info("Scam complaints increased by 18% this week")

    st.success("Water storage levels remain stable")