import streamlit as st


def apply_theme() -> None:
    """Apply the shared CareerPilotAI visual theme."""

    st.markdown(
        """
        <style>
            :root {
                --navy-950: #0f172a;
                --navy-900: #172033;
                --blue-600: #2563eb;
                --blue-700: #1d4ed8;
                --teal-700: #0f766e;
                --slate-700: #334155;
                --slate-600: #475569;
                --slate-500: #64748b;
                --slate-300: #cbd5e1;
                --slate-200: #e2e8f0;
                --slate-100: #f1f5f9;
                --slate-50: #f8fafc;
                --white: #ffffff;
            }

            .stApp {
                background-color: var(--slate-50);
            }

            [data-testid="stHeader"] {
                background: transparent;
            }

            [data-testid="stSidebar"] {
                background-color: var(--navy-950);
                border-right: 1px solid rgba(255, 255, 255, 0.06);
            }

            [data-testid="stSidebar"] * {
                color: var(--white);
            }

            [data-testid="stSidebar"] label {
                color: var(--slate-300) !important;
            }

            [data-testid="stSidebar"] .stRadio label {
                padding: 0.45rem 0;
            }

            .brand-title {
                font-size: 1.55rem;
                font-weight: 750;
                color: var(--white);
                margin-bottom: 0.15rem;
            }

            .brand-subtitle {
                color: #94a3b8;
                font-size: 0.82rem;
                margin-bottom: 1.6rem;
            }

            .page-header {
                padding: 0.4rem 0 1.4rem;
            }

            .page-title {
                color: var(--navy-950);
                font-size: 2.1rem;
                font-weight: 750;
                margin-bottom: 0.35rem;
            }

            .page-description {
                color: var(--slate-600);
                font-size: 1rem;
                line-height: 1.6;
            }

            .hero-section {
                background: linear-gradient(
                    120deg,
                    var(--navy-950) 0%,
                    #1e3a8a 100%
                );
                border-radius: 1rem;
                padding: 2.2rem;
                margin-bottom: 1.6rem;
                box-shadow: 0 12px 30px rgba(15, 23, 42, 0.14);
            }

            .hero-title {
                color: var(--white);
                font-size: 2.35rem;
                font-weight: 760;
                line-height: 1.2;
                max-width: 760px;
            }

            .hero-text {
                color: var(--slate-300);
                font-size: 1.05rem;
                line-height: 1.7;
                max-width: 780px;
                margin-top: 0.9rem;
            }

            .section-heading {
                color: var(--navy-950);
                font-size: 1.45rem;
                font-weight: 730;
                margin: 1rem 0;
            }

            .metric-card,
            .tool-card,
            .content-card {
                background-color: var(--white);
                border: 1px solid var(--slate-200);
                border-radius: 0.9rem;
                box-shadow: 0 4px 16px rgba(15, 23, 42, 0.05);
            }

            .metric-card {
                padding: 1.25rem;
                min-height: 126px;
            }

            .metric-label {
                color: var(--slate-600);
                font-size: 0.78rem;
                font-weight: 650;
                text-transform: uppercase;
                letter-spacing: 0.05em;
            }

            .metric-value {
                color: var(--navy-950);
                font-size: 1.75rem;
                font-weight: 760;
                margin-top: 0.65rem;
            }

            .metric-note {
                color: var(--slate-500);
                font-size: 0.82rem;
                margin-top: 0.45rem;
            }

            .tool-card {
                padding: 1.45rem;
                min-height: 205px;
            }

            .tool-code {
                color: var(--blue-600);
                font-size: 0.74rem;
                font-weight: 750;
                text-transform: uppercase;
                letter-spacing: 0.08em;
                margin-bottom: 0.85rem;
            }

            .tool-title {
                color: var(--navy-950);
                font-size: 1.25rem;
                font-weight: 730;
                margin-bottom: 0.6rem;
            }

            .tool-description {
                color: var(--slate-600);
                font-size: 0.95rem;
                line-height: 1.65;
            }

            .content-card {
                padding: 1.4rem;
                margin-bottom: 1rem;
            }

            .secondary-note {
                background: #eff6ff;
                color: #1e3a8a;
                border-left: 4px solid var(--blue-600);
                padding: 1rem 1.1rem;
                border-radius: 0.55rem;
                margin-top: 1rem;
            }

            div.stButton > button {
                width: 100%;
                min-height: 46px;
                border-radius: 0.6rem;
                border: 1px solid var(--blue-600);
                background-color: var(--blue-600);
                color: var(--white);
                font-weight: 650;
                transition:
                    background-color 0.15s ease,
                    border-color 0.15s ease;
            }

            div.stButton > button:hover {
                background-color: var(--blue-700);
                border-color: var(--blue-700);
                color: var(--white);
            }

            div[data-testid="stFileUploader"] {
                background-color: var(--white);
                border: 1px solid var(--slate-200);
                border-radius: 0.8rem;
                padding: 0.5rem;
            }

            textarea,
            input {
                border-radius: 0.55rem !important;
            }

            hr {
                border-color: rgba(255, 255, 255, 0.13) !important;
            }
        </style>
        """,
        unsafe_allow_html=True,
    )