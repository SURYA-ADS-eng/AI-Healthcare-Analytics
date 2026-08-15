import os
import runpy
import streamlit as st
from utils import load_css
from components.sidebar import show_sidebar
from components.header import show_header
from components.metrics import show_metrics
from components.cards import disease_cards
from components.footer import show_footer

st.set_page_config(
    page_title="Healthcare Analytics",
    page_icon="🏥",
    layout="wide",
)

# Add a simple page router in the sidebar so all modules are reachable
PAGES = {
    "Home": None,
    "Heart Disease": "1_Heart_Disease.py",
    "Diabetes": "2_Diabetes.py",
    "Kidney Disease": "3_Kidney_Disease.py",
    "Parkinsons": "4_Parkinsons.py",
    "Model Performance": "5_Model_Performance.py",
    "Data Insights": "6_Data_Insights.py",
    "About": "7_About.py",
}

load_css("app/assets/styles.css")
show_sidebar()

# Navigation selector
selection = st.sidebar.selectbox("Navigate", list(PAGES.keys()), index=0)

# If a non-home page is selected, execute its script from the pages folder
if selection != "Home":
    page_file = PAGES[selection]
    page_path = os.path.join(os.path.dirname(__file__), "pages", page_file)
    if os.path.exists(page_path):
        runpy.run_path(page_path, run_name="__main__")
        st.stop()

show_header()

st.divider()

#st.image("app/assets/healthcare_banner.jpg", use_container_width=True)

st.divider()

st.header("📌 Project Overview")

st.write(
    """
This AI-powered platform predicts multiple diseases using Machine Learning.
"""
)

st.divider()

st.header("📊 Project Statistics")

show_metrics()

st.divider()

st.header("🩺 Disease Modules")

disease_cards()

show_footer()