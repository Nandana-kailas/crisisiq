import streamlit as st
import joblib
import numpy as np

from src.history import save_prediction

model = joblib.load("models/water_model.pkl")

def show():

    st.title("💧 Water Quality Prediction")
    st.write("THIS IS THE NEW WATER PAGE")