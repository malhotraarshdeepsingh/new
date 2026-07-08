import streamlit as st


STEPS = [

    "Quality Analysis",

    "Image Preprocessing",

    "Classification",

    "OCR",

    "AI Extraction",

    "Validation",

    "Decision Engine",

]


def render(current_step=-1):

    st.subheader("⚙️ Processing Pipeline")

    for index, step in enumerate(STEPS):

        if index < current_step:

            st.success(f"✅ {step}")

        elif index == current_step:

            st.info(f"⏳ {step}")

        else:

            st.write(f"⬜ {step}")