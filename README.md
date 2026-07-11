# 🚨 CrisisIQ – AI Predictive Risk Intelligence Platform

> An AI-powered platform that predicts and monitors public risks using Machine Learning, Data Analytics, and Live APIs.

---

## 📌 Overview

CrisisIQ is an intelligent decision-support platform designed to help citizens and authorities identify potential public risks before they become critical.

The platform combines multiple Machine Learning models, real-time weather data, and analytics into a single dashboard.

---

## ✨ Features

### 🌊 Flood Prediction
- Predicts flood risk using a trained Machine Learning model.
- Uses environmental parameters such as rainfall, humidity, temperature, and related features.

### 🦠 Disease Prediction
- Predicts disease risk using Machine Learning.

### 💧 Water Quality Prediction
- Predicts whether water is safe (potable) using a trained ML model.

### 🌦 Live Weather Dashboard
- Retrieves live weather information using the OpenWeather API.
- Displays:
  - Temperature
  - Humidity
  - Wind Speed
  - Atmospheric Pressure
  - Weather Condition

### 📊 Dashboard
- Unified interface for all prediction modules.
- Displays alerts and analytics.

### 📜 Prediction History
- Automatically stores every prediction.
- Displays recent prediction history.

### 📥 CSV Export
- Download prediction history as a CSV file.

---

# 🧠 Machine Learning Models

| Module | Algorithm |
|----------|-----------|
| Flood Prediction | Random Forest Classifier |
| Disease Prediction | Random Forest Classifier |
| Water Prediction | Random Forest Classifier |

---

# 🛠 Tech Stack

### Programming Language
- Python

### Machine Learning
- Scikit-learn
- Pandas
- NumPy

### Web Framework
- Streamlit

### Data Visualization
- Streamlit Charts

### API
- OpenWeather API

### Model Storage
- Joblib

---

# 📂 Project Structure

```
CrisisIQ
│
├── app.py
├── requirements.txt
├── README.md
│
├── data/
│   ├── flood_data.csv
│   ├── disease_data.csv
│   └── water_data.csv
│
├── models/
│   ├── flood_model.pkl
│   ├── disease_model.pkl
│   └── water_model.pkl
│
├── dashboard/
│   ├── home.py
│   ├── flood.py
│   ├── disease.py
│   ├── water.py
│   ├── weather.py
│   └── history.py
│
├── src/
│   ├── train_model.py
│   ├── train_disease.py
│   ├── train_water.py
│   ├── weather_api.py
│   ├── flood_utils.py
│   └── history.py
│
└── history.csv
```

---

# 🚀 Installation

Clone the repository

```bash
git clone https://github.com/yourusername/CrisisIQ.git
```

Go to the project directory

```bash
cd CrisisIQ
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run the application

```bash
streamlit run app.py
```

---

# 📈 Current Modules

- ✅ Flood Prediction
- ✅ Disease Prediction
- ✅ Water Quality Prediction
- ✅ Live Weather API
- ✅ Dashboard
- ✅ Prediction History
- ✅ CSV Export

---

# 🔮 Future Enhancements

- 🚦 Traffic Congestion Prediction
- 🚨 Scam Trend Prediction
- 🤖 AI Recommendation Engine
- 📄 PDF Report Generation
- 📱 SMS & Email Alerts
- 🌍 Interactive Risk Map
- ☁ Cloud Deployment
- 📊 Advanced Analytics Dashboard

---

# 🎯 Applications

- Smart Cities
- Disaster Management
- Government Agencies
- Public Health Monitoring
- Environmental Monitoring
- Water Resource Management

---

# 👩‍💻 Developer

**Nandana Kailas**

B.Tech Computer Science & Engineering

AI & Data Analytics Enthusiast

---

# 📄 License

This project is developed for educational and portfolio purposes.