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

            rows = []

            for item in fields:

                value1 = item["left_value"] or "—"

                value2 = item["right_value"] or "—"

                field_score = item["score"]

                if value1 == "—" or value2 == "—":

                    result = "⚪ Missing"

                elif field_score >= 95:

                    result = "🟢 Match"

                elif field_score >= 85:

                    result = "🟡 Similar"

                else:

                    result = "🔴 Mismatch"

                rows.append(

                    {

                        "Field": item["field"]

                        .replace("_", " ")

                        .title(),

                        document_1.replace("_", " ").title(): value1,

                        document_2.replace("_", " ").title(): value2,

                        "Result": result,

                    }

                )

            st.table(rows)