import tempfile
import time
import streamlit as st

from ui_config import configure_page

from components.header import render as header
from components.metrics import render as metrics
from components.workflow_selector import render as workflow_selector
from components.upload import render as upload
from components.summary import render as summary
from components.timeline import render as timeline
from components.runner import render as runner
from components.state import initialize
from components.document_cards import render as documents
from components.cross_match import render as cross_match
from components.decision_card import render as decision_card
from components.performance_card import render as performance_card

from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import os

print("=" * 60)
print("APP FILE:", __file__)
print("CWD:", os.getcwd())
print("=" * 60)

from orchestrator.orchestrator import Orchestrator


def save_uploaded_files(files):

    paths = []

    for file in files:

        suffix = "." + file.name.split(".")[-1]

        temp = tempfile.NamedTemporaryFile(

            delete=False,

            suffix=suffix,

        )

        temp.write(file.read())

        temp.close()

        paths.append(temp.name)

    return paths

def update_progress(placeholder, step):

    with placeholder.container():

        timeline(step)


def main():

    configure_page()

    initialize()

    header()

    workflow, mode = workflow_selector()

    metrics(

        st.session_state.case

    )

    left, right = st.columns([1, 1])

    with left:

        uploaded = upload()

        run = runner()

    with right:

        summary(

            st.session_state.case

        )

    st.divider()

    documents(

        st.session_state.case

    )

    # ----------------------------------------
    # Cross Document Verification
    # ----------------------------------------

    if st.session_state.case:

        decision = st.session_state.case.get(
            "decision"
        )

        if decision:

            st.divider()

            cross_match(
                decision.get("cross_matches", [])
            )

    # ----------------------------------------
    # Final Decision
    # ----------------------------------------

    if st.session_state.case:

        decision = st.session_state.case.get(
            "decision"
        )

        if decision:

            st.divider()

            decision_card(
                decision
            )

    st.divider()

    case = st.session_state.case

    timings = {}

    if case:

        timings = case.get(
            "metadata",
            {},
        ).get(
            "timings",
            {},
        )

    performance_card(
        timings=timings,
    )

    pipeline_placeholder = st.empty()

    if uploaded and run and not st.session_state.running:

        st.session_state.running = True

        try:

            image_paths = save_uploaded_files(
                uploaded
            )

            orchestrator = Orchestrator()

            with st.spinner(
                "🔍 Running verification pipeline..."
            ):

                with pipeline_placeholder.container():
                    timeline(0)

                time.sleep(0.3)

                with pipeline_placeholder.container():
                    timeline(1)

                time.sleep(0.3)

                with pipeline_placeholder.container():
                    timeline(2)

                time.sleep(0.3)

                case = orchestrator.verify_case(

                    workflow=workflow,

                    images=image_paths,

                    progress_callback=lambda step: update_progress(pipeline_placeholder, step),

                )

                with pipeline_placeholder.container():
                    timeline(7)

            st.session_state.case = case

        finally:

            st.session_state.running = False

        st.rerun()


if __name__ == "__main__":

    main()