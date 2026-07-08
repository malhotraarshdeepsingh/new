import streamlit as st


def render(case=None):

    c1, c2, c3, c4 = st.columns(4)

    if case is None:

        docs = 0

        confidence = "--"

        risk = "--"

        decision = "READY"

    else:

        docs = len(

            case["documents"]

        )

        confidence = case["decision"].get(

            "confidence",

            "--",

        )

        risk = case["decision"].get(

            "risk",

            "--",

        )

        decision = case["status"]

    c1.metric(

        "Documents",

        docs,

    )

    c2.metric(

        "Confidence",

        confidence,

    )

    c3.metric(

        "Risk",

        risk,

    )

    c4.metric(

        "Decision",

        decision,

    )

    st.divider()