# 🌍 Air Quality Prediction & Health Impact System

End-to-end Machine Learning project predicting Air Quality Index (AQI) categories using XGBoost, deployed as a full-stack Flask web application with Docker on Hugging Face Spaces.

![Python](https://img.shields.io/badge/Python-3.10-blue)
![XGBoost](https://img.shields.io/badge/XGBoost-Model-orange)
![Flask](https://img.shields.io/badge/Flask-Web%20App-green)
![Docker](https://img.shields.io/badge/Docker-Containerized-blue)
![License](https://img.shields.io/badge/License-MIT-yellow)

---

## 📋 Project Overview

**AirQuality AI** classifies air quality into 6 categories (Good, Satisfactory, Moderate, Poor, Very Poor, Severe) based on atmospheric pollutant measurements. The model is deployed as an interactive Flask web application with user authentication, dynamic dashboard, and REST API.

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

- **Source**: [Air Quality Data in India (2015–2020)](https://www.kaggle.com/datasets/rohanrao/air-quality-data-in-india)
- **Size**: 24,850 observations × 25 features (after cleaning)
- **Cities**: 26 Indian cities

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
├── data/                      # Dataset (raw & processed)
├── models/                    # Saved model artifacts (.pkl)
├── notebooks/                 # Jupyter notebooks (EDA & modeling)
├── reports/                   # PDF reports & poster
├── src/                       # Python source code
├── static/                    # CSS, JS, images
├── templates/                 # HTML templates (Flask)
├── app.py                     # Flask application
├── main.py                    # Entry point
├── Dockerfile                 # Docker configuration
├── requirements.txt           # Python dependencies
├── .gitignore
└── README.md
\`\`\`

---

## 🚀 Quick Start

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

## 🌐 Live Demo

🔗 [Try it on Hugging Face Spaces](https://huggingface.co/spaces/YOUR-USERNAME/airquality-ai)

---

## 🔬 Methodology

1. **Data Cleaning**: removed Xylene (>60% missing), reconstructed AQI_Bucket
2. **Feature Engineering**: temporal features, pollution ratios, interaction terms
3. **Pipeline Design**: imputation, scaling and encoding inside Scikit-learn Pipeline → **no data leakage**
4. **Model Training**: compared 4 models with stratified 5-fold cross-validation
5. **Deployment**: Flask + Docker + Hugging Face Spaces

---

## 📈 Future Improvements

- Real-time IoT sensor integration
- Migration from SQLite to PostgreSQL
- SHAP for model explainability
- LSTM for time-series forecasting
- Geographical AQI mapping

---

## 👥 Authors

- **HMIMID Mohammed**
- **GRANDI Soukaina**

**Supervisors**: Pr. EL HABIB Ben Lahmer & Pr. Salma Hannouni  
**Institution**: Faculté des Sciences Ben M'Sick — Université Hassan II de Casablanca  
**Program**: Master IA / DSBD — Academic Year 2025–2026

---

## 📜 License

This project is licensed under the MIT License.