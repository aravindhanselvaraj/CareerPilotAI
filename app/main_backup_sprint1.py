import streamlit as st

from theme import apply_theme


st.set_page_config(
    page_title="CareerPilotAI",
    layout="wide",
    initial_sidebar_state="expanded",
)

apply_theme()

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

if navigation == "Dashboard":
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

elif navigation == "Resume Analyzer":
    st.markdown(
        """
        <div class="page-header">
            <div class="page-title">Resume Analyzer</div>
            <div class="page-description">
                Upload a resume to review its content, structure and role relevance.
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    uploaded_resume = st.file_uploader(
        "Upload resume",
        type=["pdf", "docx"],
        help="Supported formats: PDF and DOCX",
    )

    if uploaded_resume is not None:
        st.success(f"{uploaded_resume.name} uploaded successfully.")
        st.info("Resume text extraction will be added in the next development step.")

elif navigation == "ATS Matching":
    st.markdown(
        """
        <div class="page-header">
            <div class="page-title">ATS Matching</div>
            <div class="page-description">
                Compare a resume against a job description.
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    resume_file = st.file_uploader(
        "Upload resume",
        type=["pdf", "docx"],
        key="ats_resume",
    )

    job_description = st.text_area(
        "Job description",
        placeholder="Paste the complete job description here",
        height=260,
    )

    if st.button("Run ATS Analysis"):
        if resume_file is not None and job_description.strip():
            st.success("Files received. The scoring engine will be added next.")
        else:
            st.warning("Upload a resume and enter the job description.")

elif navigation == "Skill Gap Analysis":
    st.markdown(
        """
        <div class="page-header">
            <div class="page-title">Skill Gap Analysis</div>
            <div class="page-description">
                Identify skills required for your selected career pathway.
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown(
        f"""
        <div class="secondary-note">
            Current role selection: <strong>{target_role}</strong>
        </div>
        """,
        unsafe_allow_html=True,
    )

elif navigation == "Interview Preparation":
    st.markdown(
        """
        <div class="page-header">
            <div class="page-title">Interview Preparation</div>
            <div class="page-description">
                Prepare structured interview questions and practice topics.
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.write(f"Selected role: **{target_role}**")

elif navigation == "Learning Roadmap":
    st.markdown(
        """
        <div class="page-header">
            <div class="page-title">Learning Roadmap</div>
            <div class="page-description">
                Build a practical study plan around your target role and schedule.
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    hours = st.slider(
        "Daily study time",
        min_value=1.0,
        max_value=5.0,
        value=2.5,
        step=0.5,
    )

    st.write(
        f"Roadmap target: **{target_role}** with **{hours} hours per day**."
    )