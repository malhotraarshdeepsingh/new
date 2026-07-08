import streamlit as st


def render(fields: dict):

    if not fields:

        st.info("No extracted fields.")

        return

    table = []

    for key, value in fields.items():

        table.append(

            {

                "Field": key.replace(

                    "_",
                    " ",
                ).title(),

                "Value": value,

            }

        )

    st.dataframe(

        table,

        use_container_width=True,

        hide_index=True,

    )