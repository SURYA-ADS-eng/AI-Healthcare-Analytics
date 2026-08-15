import os
import pickle
import joblib
import streamlit as st
import pandas as pd
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from fuzzy_logic import FuzzyHealthRiskClassifier, create_fuzzy_visualizations

st.set_page_config(
    page_title="Heart Disease Prediction",
    page_icon="❤️",
    layout="wide"
)

st.title("❤️ Heart Disease Prediction")

col1, col2 = st.columns(2)

with col1:
    age = st.number_input("Age", 1, 120, value=50)
    sex = st.selectbox("Sex", ["Male", "Female"])
    chest_pain = st.selectbox("Chest Pain Type", [0, 1, 2, 3], index=0)
    resting_bp = st.number_input("Resting Blood Pressure", value=120.0)

with col2:
    cholesterol = st.number_input("Cholesterol", value=200.0)
    fasting_bs = st.selectbox("Fasting Blood Sugar", [0, 1])
    max_hr = st.number_input("Maximum Heart Rate", value=150.0)
    exercise = st.selectbox("Exercise Induced Angina", [0, 1])

# Load model and feature ordering
MODEL_PATH = os.path.normpath(os.path.join(os.path.dirname(__file__), "..", "..", "models", "heart_model.pkl"))
FEAT_PATH = os.path.normpath(os.path.join(os.path.dirname(__file__), "..", "..", "models", "heart_features.pkl"))

model = None
features = None
if os.path.exists(MODEL_PATH) and os.path.exists(FEAT_PATH):
    try:
        with open(FEAT_PATH, "rb") as f:
            features = pickle.load(f)
        model = joblib.load(MODEL_PATH)
    except Exception:
        try:
            with open(MODEL_PATH, "rb") as f:
                model = pickle.load(f)
        except Exception:
            pass

fuzzy_classifier = FuzzyHealthRiskClassifier()

if st.button("Predict", type="primary"):
    if model is None or features is None:
        st.error("Model not available.")
    else:
        sex_val = 1 if sex == "Male" else 0
        row = {}
        for feat in features:
            if feat == "age":
                row[feat] = age
            elif feat == "sex":
                row[feat] = sex_val
            elif feat == "cp":
                row[feat] = chest_pain
            elif feat == "trestbps":
                row[feat] = resting_bp
            elif feat == "chol":
                row[feat] = cholesterol
            elif feat == "fbs":
                row[feat] = fasting_bs
            elif feat == "thalch":
                row[feat] = max_hr
            elif feat == "exang":
                row[feat] = exercise
            else:
                row[feat] = 0

        X = pd.DataFrame([row], columns=features)
        try:
            if hasattr(model, "predict_proba"):
                ml_prob = model.predict_proba(X)[0][1]
                fuzzy_result = fuzzy_classifier.classify(ml_prob)
                
                st.divider()
                st.markdown(create_fuzzy_visualizations(fuzzy_result), unsafe_allow_html=True)
                
                col1, col2 = st.columns(2)
                with col1:
                    st.write("**Memberships:**")
                    for level, value in fuzzy_result['all_memberships'].items():
                        st.write(f"• {level}: {value}%")
                
                with col2:
                    st.write("**Recommendations:**")
                    for rec in fuzzy_result['recommendations']:
                        st.write(f"• {rec}")
        except Exception as e:
            st.error(f"Prediction failed: {e}")