import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
import joblib

# Load dataset
data = pd.read_csv("data/flood_data.csv")

# Features
X = data[["Rainfall","Temperature","Humidity","River_Level"]]

# Target
y = data["Flood"]

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# Create model
model = RandomForestClassifier()

# Train model
model.fit(X_train, y_train)

# Accuracy
accuracy = model.score(X_test, y_test)

print("Accuracy :", accuracy)

# Save model
joblib.dump(model, "models/flood_model.pkl")

print("Model Saved Successfully!")