import streamlit as st


def render(case=None):

    st.subheader(

        "📋 Verification Summary"

    )

    if case is None:

        st.info(

            "Upload documents to begin verification."

        )

        return

    decision = case.get(

        "decision",

        {},

    )

    col1, col2 = st.columns(2)

    with col1:

        st.text(

            "Case ID"

        )

        st.code(

            case["case_id"]

        )

        st.text(

            "Workflow"

        )

        st.write(

            case["workflow"].upper()

        )

    with col2:

        st.text(

            "Status"

        )

        st.success(

            case["status"]

        )

        st.text(

            "Processing Time"

        )

        st.write(

            f"{case['metadata']['processing_time']} sec"

        )

    st.markdown("---")

    st.markdown(

        "**Missing Documents**"

    )

    missing = decision.get(

        "missing_documents",

        [],

    )

    if missing:

        for doc in missing:

            st.warning(doc)

    else:

        st.success(

            "None"
        )