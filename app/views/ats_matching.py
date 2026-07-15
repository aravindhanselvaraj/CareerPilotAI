import streamlit as st


def show() -> None:
    """Display the ATS Matching page."""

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