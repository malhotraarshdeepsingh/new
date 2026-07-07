import streamlit as st


def configure_page():

    st.set_page_config(

        page_title="KYC/KYB AI Platform",

        page_icon="🏦",

        layout="wide",

        initial_sidebar_state="collapsed",

    )

    load_css()


def load_css():

    css_path = "ui/assets/styles.css"

    with open(css_path) as f:

        st.markdown(

            f"<style>{f.read()}</style>",

            unsafe_allow_html=True,

        )