import streamlit as st


STEPS = [

    "Quality Analysis",

    "Image Preprocessing",

    "Classification",

    "OCR",

    "AI Extraction",

    "Decision Engine",

]


def render(current):

    st.subheader("⚙ Verification Progress")

    for i, step in enumerate(STEPS):

        if i < current:

            st.success(f"✓ {step}")

        elif i == current:

            st.info(f"⏳ {step}")

        else:

            st.write(f"○ {step}")