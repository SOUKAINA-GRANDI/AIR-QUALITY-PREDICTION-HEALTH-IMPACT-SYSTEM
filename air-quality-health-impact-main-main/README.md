# 🌍 Air Quality Prediction & Health Impact System

End-to-end Machine Learning project predicting Air Quality Index (AQI) categories using XGBoost, deployed as a full-stack Flask web application with Docker on Hugging Face Spaces.

![Python](https://img.shields.io/badge/Python-3.10-blue)
![XGBoost](https://img.shields.io/badge/XGBoost-Model-orange)
![Flask](https://img.shields.io/badge/Flask-Web%20App-green)
![Docker](https://img.shields.io/badge/Docker-Containerized-blue)
![Live Demo](https://img.shields.io/badge/Live%20Demo-Hugging%20Face-yellow)
![License](https://img.shields.io/badge/License-MIT-green)

---

## 🌐 Live Demo

🔗 **Try the application now**: [https://mohammedhmimid-airquality-ai.hf.space/](https://mohammedhmimid-airquality-ai.hf.space/)

> Enter your air pollution measurements and get an instant prediction of the air quality category along with health recommendations.

---

## 📋 Project Overview

**AirQuality AI** is an end-to-end Machine Learning system that classifies air quality into 6 categories (Good, Satisfactory, Moderate, Poor, Very Poor, Severe) based on atmospheric pollutant measurements. The trained model is deployed as an interactive Flask web application with user authentication, dynamic dashboard, and REST API.

### 🎯 Key Features

- ✅ Multi-class AQI classification with **XGBoost**
- ✅ Clean ML pipeline with **no data leakage**
- ✅ Interactive web application with **Flask**
- ✅ User authentication and prediction history
- ✅ Dynamic dashboard (**Matplotlib** & **Seaborn**)
- ✅ REST API for external integration
- ✅ Containerized with **Docker** and deployed on **Hugging Face Spaces**

---

## 📊 Dataset

- **Source**: [Air Quality Data in India (2015–2020)](https://www.kaggle.com/datasets/rohanrao/air-quality-data-in-india) — Kaggle
- **Size**: 24,850 observations × 25 features (after cleaning)
- **Cities**: 26 Indian cities
- **Target**: AQI_Bucket (6 classes)

### Features

| Category | Variables |
|---|---|
| Pollutants | PM2.5, PM10, NO, NO2, NOx, NH3, CO, SO2, O3, Benzene, Toluene |
| Temporal | Year, Month, Day, DayOfWeek, Season |
| Engineered | Total_Pollution, PM_Ratio, NO2_O3_Interaction, Fine_Pollution_Dominant, Extreme_PM25 |

---

## 🧠 Model Performance

Four models were compared. **XGBoost** was selected as the final model.

| Model | Accuracy | F1-macro | ROC-AUC |
|---|---:|---:|---:|
| **XGBoost** ⭐ | **0.7958** | **0.7832** | **0.9688** |
| Random Forest | 0.7940 | 0.7830 | 0.9685 |
| Decision Tree | 0.7606 | 0.7416 | 0.9356 |
| Logistic Regression | 0.7344 | 0.7179 | 0.9522 |

---

## 📁 Project Structure

\`\`\`
.
├── data/                # Raw and processed datasets
├── models/              # Saved model artifacts (.pkl)
├── notebooks/           # Jupyter notebooks (EDA & modeling)
├── reports/             # PDF reports & poster
├── src/                 # Python source code
├── static/              # CSS, JS, images
├── templates/           # HTML templates (Flask)
├── app.py               # Flask application
├── main.py              # Entry point
├── Dockerfile           # Docker configuration
├── requirements.txt     # Python dependencies
├── .gitignore
└── README.md
\`\`\`

---

## 🚀 Quick Start (Local)

### 1. Clone the repository
\`\`\`bash
git clone https://github.com/SOUKAINA-GRANDI/AIR-QUALITY-PREDICTION-HEALTH-IMPACT-SYSTEM.git
cd AIR-QUALITY-PREDICTION-HEALTH-IMPACT-SYSTEM
\`\`\`

### 2. Create a virtual environment
\`\`\`bash
python -m venv venv
venv\\Scripts\\activate          # Windows
source venv/bin/activate        # Linux/Mac
\`\`\`

### 3. Install dependencies
\`\`\`bash
pip install -r requirements.txt
\`\`\`

### 4. Run the application
\`\`\`bash
python app.py
\`\`\`

Open your browser at **http://localhost:5000**

---

## 🐳 Docker Deployment

\`\`\`bash
docker build -t airquality-ai .
docker run -p 7860:7860 airquality-ai
\`\`\`

Then visit **http://localhost:7860**

---

## 🔬 Methodology

1. **Data Cleaning**: removed Xylene column (>60% missing), reconstructed AQI_Bucket from AQI thresholds
2. **Feature Engineering**: created temporal, seasonal, and pollution interaction features
3. **No Data Leakage**: AQI removed from features; imputation, scaling, and encoding placed inside Scikit-learn Pipeline applied after train/test split
4. **Model Comparison**: trained and evaluated 4 models with stratified 5-fold cross-validation
5. **Final Model**: XGBoost with sample_weight for class imbalance handling
6. **Deployment**: Flask app containerized with Docker and deployed on Hugging Face Spaces

---

## 📈 Future Improvements

- 🌐 Real-time IoT sensor integration
- 🗄️ Migration from SQLite to PostgreSQL
- 🔍 SHAP integration for model explainability
- ⏰ LSTM model for time-series forecasting
- 🗺️ Geographical AQI mapping interface
---

## 🔗 Links

- 🌐 **Live Demo**: [https://mohammedhmimid-airquality-ai.hf.space/](https://mohammedhmimid-airquality-ai.hf.space/)
- 📂 **GitHub Repository**: [SOUKAINA-GRANDI/AIR-QUALITY-PREDICTION-HEALTH-IMPACT-SYSTEM](https://github.com/SOUKAINA-GRANDI/AIR-QUALITY-PREDICTION-HEALTH-IMPACT-SYSTEM)
- 📊 **Dataset**: [Kaggle - Air Quality Data in India](https://www.kaggle.com/datasets/rohanrao/air-quality-data-in-india)

---

## 📜 License

This project is licensed under the MIT License.
