import streamlit as st

from components.document_card import render as card


def render(case):

    st.subheader(

        "📑 Processed Documents"

    )

    if not case:

        st.info(

            "No processed documents."

        )

        return

    documents = case.get(

        "documents",

        {},

    )

    if not documents:

        st.warning(

            "No documents found."

        )

        return

    for document in documents.values():

        card(document)