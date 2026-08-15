import os
import pickle
import joblib
import streamlit as st
import pandas as pd
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from fuzzy_logic import FuzzyHealthRiskClassifier, create_fuzzy_visualizations

st.set_page_config(
    page_title="Parkinsons Prediction",
    page_icon="🧠",
    layout="wide",
)

st.title("🧠 Parkinsons Disease Check")

data_path = os.path.normpath(os.path.join(os.path.dirname(__file__), "..", "..", "datasets", "parkinsons", "parkinsons_cleaned.csv"))
df = None
if os.path.exists(data_path):
    df = pd.read_csv(data_path)

MODEL_PATH = os.path.normpath(os.path.join(os.path.dirname(__file__), "..", "..", "models", "parkinsons_model.pkl"))
FEAT_PATH = os.path.normpath(os.path.join(os.path.dirname(__file__), "..", "..", "models", "parkinsons_features.pkl"))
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

if features is None:
    st.error("Feature metadata not found.")
else:
    if df is not None and len(features) > 20:
        st.subheader("Select Sample Row or Enter Values")
        sample_idx = st.selectbox("Choose sample row index", options=list(df.index[:50]))
        sample = df.loc[sample_idx]
        
        if st.button("Predict Sample", type="primary"):
            X = pd.DataFrame([sample[features].values], columns=features)
            try:
                if hasattr(model, "predict_proba") and model is not None:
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
    else:
        st.subheader("Enter Feature Values")
        inputs = {}
        cols = st.columns(3)
        for i, feat in enumerate(features):
            with cols[i % 3]:
                inputs[feat] = st.number_input(feat, value=0.0)
        
        if st.button("Predict", type="primary"):
            X = pd.DataFrame([inputs], columns=features)
            try:
                if hasattr(model, "predict_proba") and model is not None:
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
