
import os
import pickle
import joblib
import streamlit as st
import pandas as pd
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from fuzzy_logic import FuzzyHealthRiskClassifier, create_fuzzy_visualizations

st.set_page_config(
    page_title="Kidney Disease Prediction",
    page_icon="🧪",
    layout="wide",
)

st.title("🧪 Kidney Disease Prediction")

col1, col2 = st.columns(2)
with col1:
    age = st.number_input("Age", min_value=0, max_value=120, value=50)
    bp = st.number_input("Blood Pressure (bp)", value=80.0)
    bgr = st.number_input("Blood Glucose Random (bgr)", value=120.0)
    bu = st.number_input("Blood Urea (bu)", value=30.0)
with col2:
    sc = st.number_input("Serum Creatinine (sc)", value=1.0)
    hemo = st.number_input("Hemoglobin", value=12.0)
    appetite = st.selectbox("Appetite", ["good", "poor"])

MODEL_PATH = os.path.normpath(os.path.join(os.path.dirname(__file__), "..", "..", "models", "kidney_model.pkl"))
FEAT_PATH = os.path.normpath(os.path.join(os.path.dirname(__file__), "..", "..", "models", "kidney_features.pkl"))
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

def build_kidney_row(features):
    row = {}
    for feat in features:
        name = feat.lower()
        if "age" in name:
            row[feat] = age
        elif name in ("bp","bloodpressure") or "blood" in name:
            row[feat] = bp
        elif "bgr" in name or "glucose" in name:
            row[feat] = bgr
        elif "bu" in name or "urea" in name:
            row[feat] = bu
        elif "sc" in name or "creatinine" in name:
            row[feat] = sc
        elif "hemo" in name:
            row[feat] = hemo
        elif "appet" in name:
            row[feat] = 1 if appetite == "good" else 0
        else:
            row[feat] = 0
    return row

if st.button("Predict", type="primary"):
    if model is None or features is None:
        st.error("Model not available.")
    else:
        X = pd.DataFrame([build_kidney_row(features)], columns=features)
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
