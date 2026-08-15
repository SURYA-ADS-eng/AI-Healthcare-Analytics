import streamlit as st

def show_metrics():

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Datasets", "4")

    c2.metric("ML Models", "5")

    c3.metric("Diseases", "4")

    c4.metric("Best Accuracy", "97.5%")