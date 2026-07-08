import streamlit as st


def render(ocr):

    st.subheader("📝 OCR Summary")

    c1, c2, c3 = st.columns(3)

    c1.metric(
        "Confidence",
        f"{ocr.get('average_confidence',0)*100:.1f}%",
    )

    c2.metric(
        "Words",
        ocr.get("words", 0),
    )

    c3.metric(
        "Lines",
        ocr.get("lines", 0),
    )

    st.progress(
        ocr.get("average_confidence", 0)
    )

    if ocr.get("raw_text"):

        with st.expander("View OCR Text"):

            st.text(
                ocr["raw_text"]
            )