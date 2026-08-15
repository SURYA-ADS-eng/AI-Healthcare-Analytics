import streamlit as st

st.set_page_config(
	page_title="About",
	page_icon="ℹ️",
	layout="wide",
)

st.title("ℹ️ About This Project")

st.markdown(
	"""
	**AI Healthcare Analytics Platform** is a demo application that showcases
	basic ML-driven disease prediction modules (Heart, Diabetes, Kidney,
	Parkinsons) and supporting dashboards for model performance and data
	insights.

	- **Author:** Surya S
	- **Version:** 1.0

	This project is intended as an educational demo. Models and inference
	endpoints will be integrated into the UI in future updates.
	"""
)
