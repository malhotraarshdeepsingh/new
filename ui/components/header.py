import streamlit as st


def render():

    left, right = st.columns(

        [4, 1]

    )

    with left:

        st.title(

            "🏦 KYC / KYB AI Verification Platform"

        )

        st.caption(

            "Enterprise Identity Verification System"

        )

    with right:

        st.markdown(

            """
### Status

🟢 Ready
            """
        )

    st.divider()