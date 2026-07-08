import streamlit as st


def render(fields):

    st.subheader("📋 Extracted Fields")

    if not fields:

        st.warning(
            "No extracted fields."
        )

        return

    for key, value in fields.items():

        c1, c2 = st.columns([2, 4])

        c1.markdown(
            f"**{key.replace('_',' ').title()}**"
        )

        if value in [None, ""]:

            c2.error("Missing")

        else:

            c2.success(str(value))