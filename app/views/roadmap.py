import streamlit as st


def show(target_role: str) -> None:
    """Display the Learning Roadmap page."""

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