import streamlit as st

from components.field_table import render as field_table
from components.quality_card import render as quality_card
from components.ocr_card import render as ocr_card
from components.extraction_card import render as extraction_card
from components.page_quality_card import render as page_quality_card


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
        pages = document.get("pages", [])

        page_count = len(pages)

        merged = page_count > 1

        fields = document.get("fields", {})

        filled = sum(
            value not in [None, ""]
            for value in fields.values()
        )

        total = len(fields)

        avg_quality = round(
            sum(
                page["quality"]["processed"]["score"]
                for page in pages
            ) / max(page_count, 1),
            1,
        )
        
        st.divider()

        # --------------------------------------------------
        # Document Summary
        # --------------------------------------------------

        pages = document.get(

            "pages",

            [],

        )

        if pages:

            avg_quality = round(

                sum(

                    page["quality"]["processed"]["score"]

                    for page in pages

                )

                / len(pages),

                1,

            )

        else:

            avg_quality = "--"

        metric1, metric2, metric3, metric4, metric5, metric6 = st.columns(6)

        metric1.metric(

            "Avg Quality",

            avg_quality,

        )

        metric2.metric(

            "Pages",

            len(pages),

        )

        metric3.metric(

            "OCR",

            f"{round(ocr.get('average_confidence',0)*100,1)}%",

        )

        metric4.metric(

            "Status",

            status,

        )

        metric5.metric(
            "Merged",
            "Yes" if merged else "No",
        )

        metric6.metric(

            "Fields",

            f"{filled}/{total}",

        )

        st.divider()

        st.markdown("### Document Pages")

        pages = document.get(

            "pages",

            [],

        )

        if not pages:

            pages = [

                {

                    "image_path": document["image_path"],

                    "processed_image": document["processed_image"],

                }

            ]

        tabs = st.tabs(

            [

                f"Page {i+1}"

                for i in range(len(pages))

            ]

        )

        for tab, page in zip(

            tabs,

            pages,

        ):

            with tab:

                quality = page["quality"]["processed"]

                ocr = page["ocr"]

                c1, c2, c3 = st.columns(3)

                c1.metric(

                    "Quality",

                    f"{quality['score']:.1f}"

                )

                c2.metric(

                    "OCR",

                    f"{ocr['confidence']*100:.1f}%"

                )

                c3.metric(

                    "Words",

                    ocr["words"]

                )

                left, right = st.columns(2)

                with left:

                    st.markdown("#### Original")

                    st.image(

                        page["image_path"],

                        use_container_width=True,

                    )

                with right:

                    st.markdown("#### Processed")

                    st.image(

                        page["processed_image"],

                        use_container_width=True,

                    )

                page_quality_card(
                    page["quality"]
                )

                with st.expander("OCR Text"):

                    st.text(

                        page["ocr"]["text"]

                    )

                    

        st.divider()

        st.markdown(

            "### Extracted Fields"

        )

        extraction_card(
            extraction
        )

        st.divider()