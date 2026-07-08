import streamlit as st


def render():

    st.subheader("📂 Upload Documents")

    uploaded = st.file_uploader(

        "Upload one or more documents",

        type=[

            "jpg",

            "jpeg",

            "png",

            "pdf",

        ],

        accept_multiple_files=True,

        label_visibility="collapsed",

    )

    if uploaded:

        st.success(

            f"{len(uploaded)} document(s) uploaded."

        )

        with st.expander(

            "Uploaded Documents",

            expanded=True,

        ):

            for file in uploaded:

                st.write(

                    f"📄 {file.name}"

                )

    return uploaded