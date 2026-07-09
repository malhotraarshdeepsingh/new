import streamlit as st


def render(case=None):

    c1, c2, c3, c4, c5, c6 = st.columns(6)

    if case is None:

        documents = 0

        pages = 0

        confidence = "--"

        decision = "READY"

        processing_time = "--"

        workflow = "--"

    else:

        documents = len(
            case.get(
                "documents",
                {},
            )
        )

        pages = sum(

            len(

                document.get(
                    "pages",
                    [],
                )

            )

            for document in case.get(
                "documents",
                {},
            ).values()

        )

        confidence = case.get(
            "decision",
            {},
        ).get(
            "confidence",
            "--",
        )

        if confidence != "--":

            confidence = f"{confidence:.2f}%"

        decision = case.get(
            "status",
            "--",
        ).replace(
            "_",
            " ",
        ).title()

        processing_time = f"{case.get('metadata', {}).get('processing_time', '--')} s"

        workflow = case.get(
            "workflow",
            "--",
        ).upper()

    c1.metric(

        "Documents",

        documents,

    )

    c2.metric(

        "Pages",

        pages,

    )

    c3.metric(

        "Confidence",

        confidence,

    )

    c4.metric(

        "Decision",

        decision,

    )

    c5.metric(

        "Processing",

        processing_time,

    )

    c6.metric(

        "Workflow",

        workflow,

    )

    st.divider()