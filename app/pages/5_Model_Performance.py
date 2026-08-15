import os
import streamlit as st
import pandas as pd

st.set_page_config(
	page_title="Model Performance",
	page_icon="📈",
	layout="wide",
)

st.title("📈 Model Performance")

st.write("Select a report to view model metrics for that disease.")

reports = {
	"Diabetes": os.path.normpath(os.path.join(os.path.dirname(__file__), "..", "..", "reports", "diabetes_model_results.csv")),
	"Heart": os.path.normpath(os.path.join(os.path.dirname(__file__), "..", "..", "reports", "heart_model_results.csv")),
	"Kidney": os.path.normpath(os.path.join(os.path.dirname(__file__), "..", "..", "reports", "kidney_model_results.csv")),
	"Parkinsons": os.path.normpath(os.path.join(os.path.dirname(__file__), "..", "..", "reports", "parkinsons_model_results.csv")),
}

choice = st.selectbox("Report", list(reports.keys()))
report_path = reports[choice]
if os.path.exists(report_path):
	df = pd.read_csv(report_path)
	st.dataframe(df)
	# show a simple bar chart of accuracy by model
	if "Accuracy" in df.columns:
		chart_data = df.set_index("Model")["Accuracy"]
		st.bar_chart(chart_data)
else:
	st.warning("Report file not found.")
