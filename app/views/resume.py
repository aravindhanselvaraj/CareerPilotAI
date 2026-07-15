import streamlit as st


def show() -> None:
    """Display the Resume Analyzer page."""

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
        st.info(
            "Resume text extraction will be added in the next development step."
        )