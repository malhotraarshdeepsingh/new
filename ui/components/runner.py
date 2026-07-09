import streamlit as st


def render():

    st.markdown("### 🚀 Verification")

    label = (
        "Verification Running..."
        if st.session_state.running
        else "Run Verification"
    )

    run = st.button(

        label,

        type="primary",

        disabled=st.session_state.running,

        use_container_width=True,

    )

    return run