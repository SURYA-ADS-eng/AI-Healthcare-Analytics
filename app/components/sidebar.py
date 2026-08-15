import streamlit as st

def show_sidebar():
    with st.sidebar:
        #st.image("app/assets/logo.png", width=120)

        st.title("🏥 Healthcare AI")

        st.markdown("---")

        st.success("AI-Powered Disease Prediction")

        st.info(
            """
            Navigate using the pages below.
            """
        )

        st.markdown("---")

        st.write("### Developed By")
        st.write("**Surya S**")

        st.caption("AI & Data Science")