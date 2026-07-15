import streamlit as st


def show(target_role: str) -> None:
    """Display the CareerPilotAI dashboard."""

    st.markdown(
        """
        <div class="hero-section">
            <div class="hero-title">
                Build a focused career plan with measurable progress
            </div>
            <div class="hero-text">
                Review your resume, compare it against job descriptions,
                identify skill gaps, prepare for interviews and track your
                readiness from a single workspace.
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    metric_1, metric_2, metric_3 = st.columns(3)

    with metric_1:
        st.markdown(
            """
            <div class="metric-card">
                <div class="metric-label">Resume readiness</div>
                <div class="metric-value">Not assessed</div>
                <div class="metric-note">Upload a resume to begin</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with metric_2:
        st.markdown(
            f"""
            <div class="metric-card">
                <div class="metric-label">Target pathway</div>
                <div class="metric-value">{target_role}</div>
                <div class="metric-note">Selected career direction</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with metric_3:
        st.markdown(
            """
            <div class="metric-card">
                <div class="metric-label">Profile progress</div>
                <div class="metric-value">10%</div>
                <div class="metric-note">Initial setup completed</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.markdown(
        '<div class="section-heading">Career tools</div>',
        unsafe_allow_html=True,
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown(
            """
            <div class="tool-card">
                <div class="tool-code">Module 01</div>
                <div class="tool-title">Resume Analyzer</div>
                <div class="tool-description">
                    Review resume content, structure, skills, experience and
                    improvement opportunities in a clear assessment.
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.button("Open Resume Analyzer", key="dashboard_resume")

    with col2:
        st.markdown(
            """
            <div class="tool-card">
                <div class="tool-code">Module 02</div>
                <div class="tool-title">ATS Matching</div>
                <div class="tool-description">
                    Compare a resume with a job description and measure keyword,
                    experience and role alignment.
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.button("Open ATS Matching", key="dashboard_ats")

    with col3:
        st.markdown(
            """
            <div class="tool-card">
                <div class="tool-code">Module 03</div>
                <div class="tool-title">Skill Gap Analysis</div>
                <div class="tool-description">
                    Identify missing technical, business, domain and
                    communication skills for the selected role.
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.button("Open Skill Analysis", key="dashboard_skills")

    st.write("")

    col4, col5, col6 = st.columns(3)

    with col4:
        st.markdown(
            """
            <div class="tool-card">
                <div class="tool-code">Module 04</div>
                <div class="tool-title">Interview Preparation</div>
                <div class="tool-description">
                    Prepare role-specific questions, structured responses and
                    practice topics for upcoming interviews.
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.button("Open Interview Preparation", key="dashboard_interview")

    with col5:
        st.markdown(
            """
            <div class="tool-card">
                <div class="tool-code">Module 05</div>
                <div class="tool-title">Learning Roadmap</div>
                <div class="tool-description">
                    Build a practical study plan based on current knowledge,
                    target role and available learning time.
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.button("Open Learning Roadmap", key="dashboard_roadmap")

    with col6:
        st.markdown(
            """
            <div class="tool-card">
                <div class="tool-code">Module 06</div>
                <div class="tool-title">Career Progress</div>
                <div class="tool-description">
                    Track learning milestones, applications, interview
                    readiness and overall progress.
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.button("View Career Progress", key="dashboard_progress")