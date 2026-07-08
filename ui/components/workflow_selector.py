import streamlit as st


def render():

    left, right = st.columns(2)

    with left:

        workflow = st.segmented_control(

            "Workflow",

            options=[

                "KYC",

                "KYB",

            ],

            default="KYC",

        )

    with right:

        mode = st.segmented_control(

            "Processing Mode",

            options=[

                "Automatic",

                "Step-by-Step",

            ],

            default="Automatic",

        )

    st.divider()

    return workflow.lower(), mode