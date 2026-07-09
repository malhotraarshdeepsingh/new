import streamlit as st

from components.field_table import render as field_table
from components.quality_card import render as quality_card
from components.ocr_card import render as ocr_card
from components.extraction_card import render as extraction_card


def render(document):

    print("=" * 80)
    print("UI DOCUMENT")
    print(document["fields"])
    print("=" * 80)

    document_type = document.get(

        "document_type",

        "Unknown",

    ).replace(

        "_",

        " ",

    ).title()

    status = document.get(

        "status",

        "Processed",

    )

    quality = document.get(

        "quality",

        {},

    )

    original_quality = quality.get(
        "original",
        {},
    )

    processed_quality = quality.get(
        "processed",
        {},
    )

    improvement = quality.get(
        "improvement",
        0,
    )

    classification = document.get(

        "classification",

        {},

    )

    ocr = document.get(

        "ocr",

        {},

    )

    extraction = document.get(

        "fields",

        {},

    )

    with st.expander(

        f"🪪 {document_type}",

        expanded=False,

    ):

        metric1, metric2, metric3, metric4 = st.columns(4)

        metric1.metric(

            "Quality",

            f"{processed_quality.get('score','--')}",

            f"{improvement:+.1f} pts",

        )

        metric2.metric(

            "Classifier",

            f"{round(classification.get('confidence',0)*100,1)}%",

        )

        metric3.metric(

            "OCR",

            f"{round(ocr.get('average_confidence',0)*100,1)}%",

        )

        metric4.metric(

            "Status",

            status,

        )

        st.divider()

        left, right = st.columns(2)

        with left:

            st.markdown(

                "### Original Image"

            )

            if document.get(

                "image_path"

            ):

                st.image(

                    document["image_path"],

                    use_container_width=True,

                )

        with right:

            st.markdown(

                "### Processed Image"

            )

            if document.get(

                "processed_image"

            ):

                st.image(

                    document["processed_image"],

                    use_container_width=True,

                )

        st.divider()

        st.markdown(

            "### Extracted Fields"

        )

        extraction_card(
            extraction
        )

        st.divider()

        quality_card(
            quality
        )

        ocr_card(
            ocr
        )