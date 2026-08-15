import streamlit as st

def show_footer():

    st.markdown("---")

    st.markdown(
        """
<center>

Developed by **Surya S**

B.Tech Artificial Intelligence & Data Science

AI Healthcare Analytics Platform

</center>
""",
        unsafe_allow_html=True,
    )