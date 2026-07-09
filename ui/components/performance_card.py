import streamlit as st


def render(timings):

    with st.expander(
        "Processing Performance"
    ):

        for key,value in timings.items():

            st.metric(

                key.replace("_"," ").title(),

                f"{value:.2f}s",

            )   