import streamlit as st


def show(target_role: str) -> None:
    """Display the Skill Gap Analysis page."""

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