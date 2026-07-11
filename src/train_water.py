import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.impute import SimpleImputer
from sklearn.metrics import accuracy_score

# Load dataset
df = pd.read_csv("data/water_data.csv")

# Separate features and target
X = df.drop("Potability", axis=1)
y = df["Potability"]

# Fill missing values with column mean
imputer = SimpleImputer(strategy="mean")
X = imputer.fit_transform(X)

# Train Test Split
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# Train Model
model = RandomForestClassifier(
    n_estimators=200,
    random_state=42
)

model.fit(X_train, y_train)

# Accuracy
pred = model.predict(X_test)

accuracy = accuracy_score(y_test, pred)

print("Accuracy :", accuracy)

# Save Model
joblib.dump(model, "models/water_model.pkl")

print("Water Model Saved!")