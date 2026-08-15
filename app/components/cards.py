import streamlit as st

def disease_cards():

    col1, col2 = st.columns(2)

    with col1:

        st.info(
            """
## ❤️ Heart Disease

Predict cardiovascular disease using clinical parameters.
"""
        )

        st.success(
            """
## 🩸 Diabetes

Predict diabetes using medical measurements.
"""
        )

    with col2:

        st.warning(
            """
## 🩺 Kidney Disease

Predict chronic kidney disease.
"""
        )

        st.error(
            """
## 🧠 Parkinson's Disease

Predict Parkinson's disease from voice features.
"""
        )