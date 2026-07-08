import streamlit as st


def render(matches):

    st.subheader("🔍 Cross Document Verification")

    if not matches:

        st.info(

            "Not enough documents available for comparison."

        )

        return

    for match in matches:

        document_1 = match.get(

            "document_1",

            "Unknown",

        )

        document_2 = match.get(

            "document_2",

            "Unknown",

        )

        score = float(

            match.get(

                "score",

                0,

            )

        )

        fields = match.get(

            "matched_fields",

            {},

        )

        if score >= 95:

            color = "🟢"

        elif score >= 85:

            color = "🟡"

        else:

            color = "🔴"

        with st.expander(

            f"{color} "

            f"{document_1.replace('_',' ').title()}"

            f" ↔ "

            f"{document_2.replace('_',' ').title()}"

            f" ({score:.1f}%)"

        ):

            st.metric(

                "Overall Match",

                f"{score:.1f}%",

            )

            st.markdown("### Compared Fields")

            if fields:

                for field, value in fields.items():

                    if value >= 95:

                        icon = "🟢"

                    elif value >= 85:

                        icon = "🟡"

                    else:

                        icon = "🔴"

                    st.write(

                        f"{icon} "

                        f"**{field.replace('_',' ').title()}**"

                        f" : {value:.1f}%"

                    )

            else:

                st.info(

                    "No common fields found."

                )