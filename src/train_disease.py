import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier

# Load dataset
data = pd.read_csv("data/disease_data.csv")

X = data[[
    "Temperature",
    "Humidity",
    "Rainfall",
    "Population_Density",
    "Mosquito_Index",
    "Previous_Cases"
]]

y = data["Disease"]

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

model = RandomForestClassifier(random_state=42)

model.fit(X_train, y_train)

accuracy = model.score(X_test, y_test)

print(f"Accuracy: {accuracy:.2f}")

joblib.dump(model, "models/disease_model.pkl")

print("Disease model saved successfully!")