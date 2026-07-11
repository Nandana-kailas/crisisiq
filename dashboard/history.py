import streamlit as st
import pandas as pd
import os

def show():

    st.title("📜 Prediction History")

    if os.path.exists("history.csv"):

        df = pd.read_csv("history.csv")

        st.dataframe(df, use_container_width=True)

        st.download_button(
            "📥 Download History",
            df.to_csv(index=False),
            file_name="prediction_history.csv",
            mime="text/csv"
        )

    else:
        st.info("No predictions available.")