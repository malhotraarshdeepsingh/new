import streamlit as st


STATUS = {

    "VERIFIED": "🟢",

    "REVIEW": "🟡",

    "REJECTED": "🔴",

    "RETAKE_IMAGE": "🟠",

}


def render(decision):

    st.subheader("🏁 Final Decision")

    status = decision.get(

        "status",

        "UNKNOWN",

    )

    confidence = decision.get(

        "confidence",

        "--",

    )

    risk = decision.get(

        "risk",

        "--",

    )

    recommendations = decision.get(

        "recommendations",

        [],

    )

    issues = decision.get(

        "issues",

        [],

    )

    verified = decision.get(

        "verified_documents",

        [],

    )

    missing = decision.get(

        "missing_documents",

        [],

    )

    # --------------------------------------------------
    # Summary
    # --------------------------------------------------

    icon = STATUS.get(

        status,

        "⚪",

    )

    st.markdown(

        f"## {icon} {status.replace('_',' ')}"

    )

    c1, c2 = st.columns(2)

    c1.metric(

        "Confidence",

        f"{confidence}%",

    )

    c2.metric(

        "Risk",

        risk,

    )

    st.divider()

    # --------------------------------------------------
    # Reasons
    # --------------------------------------------------

    st.markdown("### 📋 Why this decision?")

    shown = False

    for issue in issues:

        shown = True

        st.error(

            issue["message"]

        )

    for doc in verified:

        shown = True

        st.success(

            f"{doc.replace('_',' ').title()} verified."

        )

    if missing:

        shown = True

        for doc in missing:

            st.warning(

                f"Missing: {doc}"

            )

    if not shown:

        st.success(

            "No issues detected."

        )

    st.divider()

    # --------------------------------------------------
    # Recommended Action
    # --------------------------------------------------

    st.markdown("### ✅ Recommended Action")

    if recommendations:

        for item in recommendations:

            st.write(

                f"• {item}"

            )

    else:

        st.success(

            "No further action required."

        )