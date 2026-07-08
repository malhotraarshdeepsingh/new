import streamlit as st


def render():

    st.markdown("### 🚀 Verification")

    run = st.button(

        "Run Verification",

        type="primary",

        use_container_width=True,

    )

    return run