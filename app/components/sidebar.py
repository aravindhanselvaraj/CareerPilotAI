import streamlit as st


def render_sidebar() -> tuple[str, str]:
    """Render the sidebar and return navigation and target role."""

    with st.sidebar:
        st.markdown(
            """
            <div class="brand-title">CareerPilotAI</div>
            <div class="brand-subtitle">Career Intelligence Platform</div>
            """,
            unsafe_allow_html=True,
        )

        navigation = st.radio(
            "Workspace",
            [
                "Dashboard",
                "Resume Analyzer",
                "ATS Matching",
                "Skill Gap Analysis",
                "Interview Preparation",
                "Learning Roadmap",
            ],
        )

        st.markdown("---")

        target_role = st.selectbox(
            "Target role",
            [
                "Business Analyst",
                "Data Analyst",
                "US Healthcare Enrollment Specialist",
            ],
        )

        st.caption(f"Active pathway: {target_role}")

    return navigation, target_role