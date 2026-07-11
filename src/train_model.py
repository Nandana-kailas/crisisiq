import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
from sklearn.preprocessing import LabelEncoder

# Load dataset
df = pd.read_csv("data/flood_data.csv")

# Encode categorical columns
label_encoder = LabelEncoder()

df["Land Cover"] = label_encoder.fit_transform(df["Land Cover"])
df["Soil Type"] = label_encoder.fit_transform(df["Soil Type"])

# Features
X = df.drop("Flood Occurred", axis=1)

# Target
y = df["Flood Occurred"]

# Split
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# Train
model = RandomForestClassifier(
    n_estimators=200,
    random_state=42
)

model.fit(X_train, y_train)

# Predict
pred = model.predict(X_test)

# Accuracy
accuracy = accuracy_score(y_test, pred)

print(f"Accuracy : {accuracy:.4f}")

# Save model
joblib.dump(model, "models/flood_model.pkl")

print("Model Saved Successfully!")