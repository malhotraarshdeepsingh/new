import streamlit as st


STATUS_UI = {

    "ACCEPT": (
        "success",
        "🟢 Accepted",
    ),

    "MANUAL_REVIEW": (
        "warning",
        "🟡 Manual Review",
    ),

    "RETAKE_IMAGE": (
        "error",
        "🔴 Retake Image",
    ),

    "USE_VLM": (
        "info",
        "🟣 Vision AI Required",
    ),

    "NEED_MORE_DOCUMENTS": (
        "info",
        "🔵 Need More Documents",
    ),

}


def render(decision):

    status = decision.get(

        "status",

        "UNKNOWN",

    )

    if hasattr(

        status,

        "name",

    ):

        status = status.name

    else:

        status = str(status)

        if "." in status:

            status = status.split(".")[-1]

    level, label = STATUS_UI.get(

        status,

        (
            "info",
            status.replace(
                "_",
                " ",
            ).title(),
        ),

    )

    getattr(

        st,

        level,

    )(label)

    st.markdown("")

    c1, c2 = st.columns(2)

    confidence = float(

        decision.get(

            "confidence",

            0,

        )

    )

    c1.metric(

        "Confidence",

        f"{confidence:.2f}%",

    )

    c2.metric(

        "Workflow",

        decision.get(

            "workflow",

            "",

        ).upper(),

    )

    st.markdown("---")

    st.markdown(

        "### ✅ Verified Documents"

    )

    verified = decision.get(

        "verified_documents",

        [],

    )

    if verified:

        for doc in verified:

            st.success(

                f"✓ {doc.replace('_', ' ').title()}"

            )

    else:

        st.info(

            "No verified documents."

        )

    missing = decision.get(

        "missing_documents",

        [],

    )

    if missing:

        st.markdown(

            "### ❌ Missing Documents"

        )

        for doc in missing:

            st.error(

                f"✗ {doc.replace('_', ' ').title()}"

            )

    recommendations = decision.get(

        "recommendations",

        [],

    )

    if recommendations:

        st.markdown(

            "### 💡 Recommendations"

        )

        for rec in recommendations:

            st.warning(

                rec.get(

                    "message",

                    "",

                )

            )