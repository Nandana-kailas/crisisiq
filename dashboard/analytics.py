import streamlit as st
import pandas as pd
import plotly.express as px

def show():

    st.title("📊 CrisisIQ Analytics Dashboard")

    df = pd.read_csv("data/flood_data.csv")

    st.subheader("Dataset Preview")
    st.dataframe(df, use_container_width=True)

    st.markdown("---")

    c1, c2 = st.columns(2)

    with c1:
        fig = px.line(
            df,
            y="Rainfall",
            markers=True,
            title="🌧 Rainfall Trend"
        )
        st.plotly_chart(fig, use_container_width=True)

    with c2:
        fig = px.bar(
            df,
            y="Humidity",
            title="💧 Humidity Analysis"
        )
        st.plotly_chart(fig, use_container_width=True)

    st.markdown("---")

    c3, c4 = st.columns(2)

    with c3:
        fig = px.scatter(
            df,
            x="Rainfall",
            y="River_Level",
            color="Flood",
            title="🌊 Rainfall vs River Level"
        )
        st.plotly_chart(fig, use_container_width=True)

    with c4:
        corr = df.corr(numeric_only=True)

        fig = px.imshow(
            corr,
            text_auto=True,
            color_continuous_scale="RdBu",
            title="🔥 Correlation Matrix"
        )

        st.plotly_chart(fig, use_container_width=True)