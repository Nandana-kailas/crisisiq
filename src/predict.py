import joblib
import pandas as pd

# Load trained model
model = joblib.load("models/flood_model.pkl")

def predict_flood(rainfall, temperature, humidity, river_level):
    data = pd.DataFrame({
        "Rainfall": [rainfall],
        "Temperature": [temperature],
        "Humidity": [humidity],
        "River_Level": [river_level]
    })

    prediction = model.predict(data)

    if prediction[0] == 1:
        return "🚨 HIGH FLOOD RISK"
    else:
        return "✅ LOW FLOOD RISK"