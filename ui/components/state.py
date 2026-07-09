import streamlit as st


def initialize():

    defaults = {

        "workflow": "kyc",

        "mode": "Automatic",

        "case": None,

        "uploaded_files": [],

        "running": False,

    }

    for key, value in defaults.items():

        if key not in st.session_state:

            st.session_state[key] = value