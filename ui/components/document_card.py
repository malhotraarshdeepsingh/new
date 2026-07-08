import streamlit as st

from components.field_table import render as field_table


def render(document):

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

            f"{quality.get('score','--')}",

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

        field_table(

            extraction

        )

        st.divider()

        st.markdown(

            "### Quality Report"

        )

        st.json(

            quality,

            expanded=False,

        )

        st.markdown(

            "### OCR"

        )

        print(ocr)

        words = ocr.get("words", 0)

        st.write(
            f"Words : {words}"
        )

        st.write(

            f"Confidence : {round(ocr.get('average_confidence',0)*100,2)}%"

        )

        if ocr.get(

            "raw_text"

        ):

            with st.expander(

                "View OCR Text"

            ):

                st.text(

                    ocr["raw_text"]

                )