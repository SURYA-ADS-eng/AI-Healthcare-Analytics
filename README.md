# 🏥 AI-Powered Healthcare Disease Risk Analytics Platform

An end-to-end Machine Learning project that predicts the risk of multiple diseases using patient health data. This platform integrates data preprocessing, exploratory data analysis (EDA), model training, evaluation, and deployment-ready machine learning models for healthcare analytics.

---

## 📌 Project Overview

This project aims to assist in the early prediction of four major diseases using Machine Learning algorithms. It demonstrates the complete data science lifecycle, from raw data preprocessing to model evaluation and deployment preparation.

### Diseases Covered
- ❤️ Heart Disease Prediction
- 🩸 Diabetes Prediction
- 🩺 Chronic Kidney Disease Prediction
- 🧠 Parkinson's Disease Prediction

---

## 🚀 Features

- Data Cleaning & Preprocessing
- Exploratory Data Analysis (EDA)
- Multiple Machine Learning Models
- Model Comparison & Performance Evaluation
- Feature Importance Analysis
- Trained Model Export (.pkl)
- Deployment-Ready Project Structure
- GitHub Version Control

---

## 🛠️ Tech Stack

### Programming Language
- Python

### Libraries
- Pandas
- NumPy
- Scikit-learn
- XGBoost
- Matplotlib
- Seaborn
- Joblib

### Tools
- Jupyter Notebook
- Git
- GitHub
- VS Code
- Anaconda

---

## 📂 Project Structure

```text
AI-Healthcare-Analytics/
│
├── datasets/
│   ├── heart/
│   ├── diabetes/
│   ├── kidney/
│   └── parkinsons/
│
├── notebooks/
│   ├── Heart Disease
│   ├── Diabetes
│   ├── Kidney Disease
│   ├── Parkinson's Disease
│   ├── Model Comparison
│   └── Final Analysis
│
├── models/
│
├── reports/
│
├── screenshots/
│
├── dashboard/
│
├── app/
│
├── requirements.txt
├── README.md
└── .gitignore
```

---

## 📊 Machine Learning Models

The following models were trained and evaluated for each disease dataset:

- Logistic Regression
- Decision Tree
- Random Forest
- Support Vector Machine (SVM)
- XGBoost

---

## 🏆 Final Selected Models

| Disease | Selected Model |
|----------|---------------|
| ❤️ Heart Disease | XGBoost |
| 🩸 Diabetes | Random Forest |
| 🩺 Kidney Disease | Random Forest |
| 🧠 Parkinson's Disease | Random Forest |

---

## 📈 Model Performance

| Disease | Accuracy |
|----------|-----------|
| ❤️ Heart Disease | 83.70% |
| 🩸 Diabetes | 77.92% |
| 🩺 Kidney Disease | 97.50% |
| 🧠 Parkinson's Disease | 92.31% |

---

## 📋 Workflow

1. Data Collection
2. Data Cleaning
3. Exploratory Data Analysis (EDA)
4. Feature Engineering
5. Model Training
6. Model Evaluation
7. Model Selection
8. Model Saving (.pkl)
9. Deployment Preparation

---

## 📌 Future Enhancements

- Streamlit Web Application
- Power BI Interactive Dashboard
- Multi-Disease Prediction System
- Explainable AI (SHAP)
- Real-Time Prediction Interface
- Cloud Deployment

---

## 📦 Installation

Clone the repository

```bash
git clone https://github.com/SURYA-ADS-eng/AI-Healthcare-Analytics.git
```

Move into the project directory

```bash
cd AI-Healthcare-Analytics
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run Jupyter Notebook

```bash
jupyter notebook
```

---

## 📸 Project Screenshots

Project screenshots will be added after the Streamlit application and dashboard development.

---

## 👨‍💻 Author

**Surya S**

B.Tech Artificial Intelligence & Data Science

GitHub: https://github.com/SURYA-ADS-eng

LinkedIn: https://linkedin/in/surya-ads

Portfolio: https://surya-ads.vercel.app

---

## ⭐ If you found this project useful, please consider giving it a Star!
=======
# AI Healthcare Analytics

Compact demo app that exposes ML-driven prediction modules (Heart, Diabetes,
Kidney, Parkinsons) and supporting dashboards for model performance and data
insights. Built with Streamlit.

## Features

- Multi-page Streamlit UI with separate prediction pages for each disease
- Dataset previews and simple data-insights views
- Model performance viewer (loads CSV reports)
- Pretrained models included in `models/` (pickle/joblib)

## Quickstart

1. Create and activate the virtual environment (Windows PowerShell):

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

2. Install dependencies:

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

3. Run the app:

```powershell
streamlit run app/Home.py
```

Open the app in your browser (default http://localhost:8501) and use the
sidebar or top-level pages:

- Home: [Home](http://localhost:8501/)
- Heart Disease: [Heart Disease](http://localhost:8501/Heart_Disease)
- Diabetes: [Diabetes](http://localhost:8501/Diabetes)
- Kidney Disease: [Kidney Disease](http://localhost:8501/Kidney_Disease)
- Parkinsons: [Parkinsons](http://localhost:8501/Parkinsons)
- Model Performance: [Model Performance](http://localhost:8501/Model_Performance)
- Data Insights: [Data Insights](http://localhost:8501/Data_Insights)
- About: [About](http://localhost:8501/About)

## Models

Pretrained models reside in the `models/` folder alongside feature-order
metadata (`*_features.pkl`). The app pages load these files to run
predictions. To replace a model, save a scikit-learn estimator using
`joblib.dump(model, 'models/<name>_model.pkl')` and export the feature order
using pickle.

## Troubleshooting

- Import errors for compiled libs (numpy, pyarrow, rpds) indicate a wheel
	mismatch for your Python version — reinstall the packages inside the
	activated `.venv` (e.g., `pip install --force-reinstall numpy pyarrow`).
- If Streamlit raises `StreamlitDuplicateElementId`, ensure widgets have
	unique `key=` values or avoid duplicate widget creation (fixed in pages).

## Next steps

- Wire additional models, improve input validation, or add visualizations.

## Screenshots

Add example screenshots to help users understand the UI. Save images under
`screenshots/` or `app/assets/` and embed them like this:

```markdown
![Home view](screenshots/home.png)
![Heart prediction](screenshots/heart_prediction.png)
```

Suggested screenshots to capture:
- Home / dashboard
- Each disease prediction page with filled inputs and results
- Model Performance chart

## Deployment

Two simple deployment options are provided below.

1) Streamlit Cloud (recommended for quick sharing)

- Push your repository to GitHub. In Streamlit Cloud, create a new app
	and point the `Main file` to `app/Home.py` and the branch to deploy.
- Ensure `requirements.txt` is present in the repo root so Streamlit Cloud
	installs dependencies automatically.

2) Docker (portable)

Create a `Dockerfile` in the repo root such as:

```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY . /app
RUN pip install --upgrade pip && pip install -r requirements.txt
EXPOSE 8501
CMD ["streamlit", "run", "app/Home.py", "--server.port", "8501", "--server.address", "0.0.0.0"]
```

Build and run:

```bash
docker build -t ai-healthcare-analytics:latest .
docker run -p 8501:8501 ai-healthcare-analytics:latest
```

Notes:
- For production, add environment variable handling for secrets and consider
	using a proper VM or container service with HTTPS.
- If deploying to other hosts (Heroku, Azure), use the appropriate start
	command (e.g., `streamlit run app/Home.py --server.port $PORT`).


