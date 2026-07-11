import pandas as pd
from datetime import datetime
import os

HISTORY_FILE = "history.csv"

def save_prediction(module, prediction, confidence):
    new_record = pd.DataFrame({
        "Time": [datetime.now().strftime("%Y-%m-%d %H:%M:%S")],
        "Module": [module],
        "Prediction": [prediction],
        "Confidence": [round(confidence, 2)]
    })

    if os.path.exists(HISTORY_FILE):
        history = pd.read_csv(HISTORY_FILE)
        history = pd.concat([history, new_record], ignore_index=True)
    else:
        history = new_record

    history.to_csv(HISTORY_FILE, index=False)