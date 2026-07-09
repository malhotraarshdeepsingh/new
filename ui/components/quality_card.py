import streamlit as st


def badge(label, passed):

    if passed:

        st.success(f"✓ {label}")

    else:

        st.error(f"✗ {label}")


def render(quality):

    original = quality["original"]

    processed = quality["processed"]

    improvement = quality.get(

        "improvement",

        0,

    )

    st.subheader("📊 Image Quality")

    c1, c2, c3 = st.columns(3)

    c1.metric(

        "Original",

        f"{original['score']:.1f}",

    )

    c2.metric(

        "Processed",

        f"{processed['score']:.1f}",

        f"{improvement:+.1f}",

    )

    c3.metric(

        "Grade",

        processed["quality"],

    )

    st.progress(

        processed["score"] / 100

    )

    st.markdown("---")

    left, right = st.columns(2)

    with left:

        st.markdown("#### Original")

        badge(

            "Blur",

            not original["blur"]["blurry"],

        )

        badge(

            "Contrast",

            not original["contrast"]["low"],

        )

        badge(

            "Brightness",

            not original["brightness"]["low"]

            and

            not original["brightness"]["overexposed"],

        )

        badge(

            "Skew",

            not original["skew"]["needs_correction"],

        )

    with right:

        st.markdown("#### Processed")

        badge(

            "Blur",

            not processed["blur"]["blurry"],

        )

        badge(

            "Contrast",

            not processed["contrast"]["low"],

        )

        badge(

            "Brightness",

            not processed["brightness"]["low"]

            and

            not processed["brightness"]["overexposed"],

        )

        badge(

            "Skew",

            not processed["skew"]["needs_correction"],

        )

    if processed["recommendations"]:

        st.markdown("---")

        st.warning(

            "Remaining Recommendations"

        )

        for item in processed["recommendations"]:

            st.write(f"• {item}")