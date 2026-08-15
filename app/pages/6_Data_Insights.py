import os
import streamlit as st
import pandas as pd

st.set_page_config(
	page_title="Data Insights",
	page_icon="🔎",
	layout="wide",
)

st.title("🔎 Data Insights")

DATASETS = {
	"Diabetes": os.path.normpath(os.path.join(os.path.dirname(__file__), "..", "..", "datasets", "diabetes", "diabetes_cleaned.csv")),
	"Heart": os.path.normpath(os.path.join(os.path.dirname(__file__), "..", "..", "datasets", "heart", "heart_cleaned.csv")),
	"Kidney": os.path.normpath(os.path.join(os.path.dirname(__file__), "..", "..", "datasets", "kidney", "kidney_cleaned.csv")),
	"Parkinsons": os.path.normpath(os.path.join(os.path.dirname(__file__), "..", "..", "datasets", "parkinsons", "parkinsons_cleaned.csv")),
}

choice = st.selectbox("Dataset", list(DATASETS.keys()))
path = DATASETS[choice]
if os.path.exists(path):
	df = pd.read_csv(path)
	st.subheader("Preview")
	st.dataframe(df.head())

	st.subheader("Summary Statistics")
	st.dataframe(df.describe())

	st.subheader("Target Distribution")
	# try common target column names
	target_cols = [c for c in ["Outcome", "classification", "status"] if c in df.columns]
	if target_cols:
		tgt = target_cols[0]
		st.bar_chart(df[tgt].value_counts())
	else:
		st.info("No common target column found for distribution plot.")
else:
	st.warning("Dataset not found.")
