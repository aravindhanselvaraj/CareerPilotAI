import streamlit as st

from components.sidebar import render_sidebar
from theme import apply_theme
from views import (
    ats_matching,
    dashboard,
    interview,
    resume,
    roadmap,
    skill_gap,
)


st.set_page_config(
    page_title="CareerPilotAI",
    layout="wide",
    initial_sidebar_state="expanded",
)

apply_theme()


def main() -> None:
    """Run the CareerPilotAI application."""

    navigation, target_role = render_sidebar()

    if navigation == "Dashboard":
        dashboard.show(target_role)

    elif navigation == "Resume Analyzer":
        resume.show()

    elif navigation == "ATS Matching":
        ats_matching.show()

    elif navigation == "Skill Gap Analysis":
        skill_gap.show(target_role)

    elif navigation == "Interview Preparation":
        interview.show(target_role)

    elif navigation == "Learning Roadmap":
        roadmap.show(target_role)


if __name__ == "__main__":
    main()