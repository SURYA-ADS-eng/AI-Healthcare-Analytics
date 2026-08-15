import os
import pickle
import joblib
import streamlit as st
import pandas as pd
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from fuzzy_logic import FuzzyHealthRiskClassifier, create_fuzzy_visualizations

st.set_page_config(
    page_title="Diabetes Prediction",
    page_icon="🩺",
    layout="wide",
)

st.title("🩺 Diabetes Prediction")

col1, col2 = st.columns(2)
with col1:
    pregnancies = st.number_input("Pregnancies", min_value=0, max_value=50, value=0)
    glucose = st.number_input("Glucose", min_value=0.0, value=120.0)
    bp = st.number_input("BloodPressure", min_value=0.0, value=70.0)
    skin = st.number_input("SkinThickness", min_value=0.0, value=20.0)
with col2:
    insulin = st.number_input("Insulin", min_value=0.0, value=100.0)
    bmi = st.number_input("BMI", min_value=0.0, value=25.0)
    dpf = st.number_input("DiabetesPedigreeFunction", min_value=0.0, value=0.5)
    age = st.number_input("Age", min_value=1, max_value=120, value=30)

MODEL_PATH = os.path.normpath(os.path.join(os.path.dirname(__file__), "..", "..", "models", "diabetes_model.pkl"))
FEAT_PATH = os.path.normpath(os.path.join(os.path.dirname(__file__), "..", "..", "models", "diabetes_features.pkl"))
model = None
features = None
if os.path.exists(FEAT_PATH):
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

def build_row_from_inputs(features):
    row = {}
    for feat in features:
        name = feat.lower()
        if "preg" in name:
            row[feat] = pregnancies
        elif any(k in name for k in ["glucose","gluc"]):
            row[feat] = glucose
        elif any(k in name for k in ["bloodpressure","bp","bloodpressure"]):
            row[feat] = bp
        elif "skin" in name:
            row[feat] = skin
        elif "insulin" in name:
            row[feat] = insulin
        elif "bmi" in name:
            row[feat] = bmi
        elif "pedigree" in name or "dpf" in name:
            row[feat] = dpf
        elif "age" in name:
            row[feat] = age
        else:
            row[feat] = 0
    return row

if st.button("Predict", type="primary"):
    if model is None or features is None:
        st.error("Model not available.")
    else:
        X = pd.DataFrame([build_row_from_inputs(features)], columns=features)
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

# placeholder removed: prediction is handled above
