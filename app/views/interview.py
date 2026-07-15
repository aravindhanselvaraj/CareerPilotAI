import streamlit as st


def show(target_role: str) -> None:
    """Display the Interview Preparation page."""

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