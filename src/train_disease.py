import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder

# Load dataset
df = pd.read_csv("data/disease_data.csv")

# Remove unwanted column if present
df = df.loc[:, ~df.columns.str.contains("^Unnamed")]

# Remove empty last column if present
if df.columns[-1] == "":
    df = df.iloc[:, :-1]

# Remove spaces from column names
df.columns = df.columns.str.strip()

# Target
y = df["prognosis"].str.strip()

# Features
X = df.drop(columns=["prognosis"])

# Encode disease names
encoder = LabelEncoder()
y = encoder.fit_transform(y)

# Train/Test split
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# Model
model = RandomForestClassifier(
    n_estimators=150,
    random_state=42
)

model.fit(X_train, y_train)

accuracy = model.score(X_test, y_test)

print("Accuracy :", accuracy)

# Save model
joblib.dump(model, "models/disease_model.pkl")

# Save encoder
joblib.dump(encoder, "models/disease_encoder.pkl")

print("Disease Model Saved!")