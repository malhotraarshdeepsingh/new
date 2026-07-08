import streamlit as st


def badge(label, passed):

    if passed:
        st.success(f"✓ {label}")
    else:
        st.error(f"✗ {label}")


def render(quality):

    st.subheader("📊 Quality Report")

    score = quality.get("score", 0)
    grade = quality.get("quality", "Unknown")

    c1, c2 = st.columns(2)

    c1.metric(
        "Overall Score",
        f"{score:.1f}",
    )

    color = {
        "Excellent": "🟢",
        "Good": "🟡",
        "Fair": "🟠",
        "Poor": "🔴",
    }

    c2.metric(
        "Grade",
        f"{color.get(grade,'⚪')} {grade}",
    )

    st.progress(score / 100)

    st.markdown("---")

    col1, col2 = st.columns(2)

    with col1:

        badge(
            "Blur",
            not quality["blur"]["blurry"],
        )

        badge(
            "Contrast",
            not quality["contrast"]["low"],
        )

        badge(
            "Brightness",
            not quality["brightness"]["low"]
            and
            not quality["brightness"]["overexposed"],
        )

    with col2:

        badge(
            "Resolution",
            quality["resolution"]["good"],
        )

        badge(
            "Perspective",
            not quality["perspective"]["correctable"],
        )

        badge(
            "Skew",
            not quality["skew"]["needs_correction"],
        )

    if quality["recommendations"]:

        st.markdown("---")
        st.warning("Recommendations")

        for item in quality["recommendations"]:

            st.write(f"• {item}")