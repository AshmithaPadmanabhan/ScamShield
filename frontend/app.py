
import streamlit as st
from backend.agent import run_agent


# ---------------- PAGE CONFIGURATION ----------------

st.set_page_config(
    page_title="ScamShield | Digital Safety",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ---------------- CUSTOM STYLING ----------------

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background-color: #F5F7FC;
}

[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #101B35, #172747);
}

[data-testid="stSidebar"] * {
    color: #FFFFFF !important;
}

.brand {
    font-size: 27px;
    font-weight: 800;
    color: #FFFFFF;
    letter-spacing: -1px;
}

.brand span {
    color: #60A5FA;
}

.sidebar-caption {
    color: #A9B8D0 !important;
    font-size: 12px;
}

.main-heading {
    font-size: 34px;
    font-weight: 800;
    color: #17233D;
    letter-spacing: -1px;
}

.subtitle {
    color: #64748B;
    font-size: 15px;
}

.section-heading {
    color: #17233D;
    font-size: 21px;
    font-weight: 700;
}

.info-card {
    background: #FFFFFF;
    padding: 22px;
    border: 1px solid #E5EAF3;
    border-radius: 14px;
    margin-bottom: 15px;
}

.risk-high {
    background: #FFF1F0;
    border: 1px solid #FECACA;
    border-radius: 14px;
    padding: 22px;
}

.risk-critical {
    background: #FFE4E6;
    border: 1px solid #FDA4AF;
    border-radius: 14px;
    padding: 22px;
}

.risk-medium {
    background: #FFF8E7;
    border: 1px solid #FDE68A;
    border-radius: 14px;
    padding: 22px;
}

.risk-low {
    background: #ECFDF5;
    border: 1px solid #A7F3D0;
    border-radius: 14px;
    padding: 22px;
}

.risk-label {
    color: #64748B;
    font-size: 13px;
    font-weight: 600;
}

.risk-value {
    font-size: 30px;
    font-weight: 800;
    margin-top: 5px;
}

.stTextArea textarea {
    background: #FFFFFF;
    border: 1px solid #DCE3EF;
    border-radius: 12px;
    font-size: 15px;
}

.stButton button {
    background: linear-gradient(90deg, #2563EB, #6366F1);
    color: white;
    border: none;
    border-radius: 10px;
    padding: 10px 25px;
    font-weight: 700;
    width: 100%;
}

.stButton button:hover {
    background: #1D4ED8;
    color: white;
    border: none;
}

.footer {
    text-align: center;
    color: #94A3B8;
    font-size: 12px;
    padding: 25px;
}

</style>
""", unsafe_allow_html=True)


# ---------------- SIDEBAR ----------------

with st.sidebar:

    st.markdown(
        '<div class="brand">🛡️ Scam<span>Shield</span></div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<p class="sidebar-caption">PERSONAL DIGITAL SAFETY</p>',
        unsafe_allow_html=True
    )

    st.divider()

    st.markdown("### Navigation")
    st.markdown("🏠  Dashboard")
    st.markdown("🔍  Message Analysis")
    st.markdown("🔗  URL Security")
    st.markdown("📧  Email Security")

    st.divider()

    st.markdown("### About ScamShield")
    st.caption(
        "An AI-powered digital safety assistant "
        "designed to identify suspicious online messages."
    )

    st.divider()

    st.markdown("🟢 AI Engine")
    st.caption("Gemini API connected through backend")


# ---------------- MAIN HEADER ----------------

st.markdown(
    '<div class="main-heading">Digital Safety Dashboard</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Your intelligent assistant for detecting '
    'suspicious messages and potential online scams.</div>',
    unsafe_allow_html=True
)

st.write("")


# ---------------- MESSAGE ANALYSIS ----------------

st.markdown(
    '<div class="section-heading">🔍 Message Analysis</div>',
    unsafe_allow_html=True
)

st.markdown(
    "Paste a suspicious SMS, email or online message below. "
    "ScamShield will analyse it using Python detection and Gemini AI."
)

user_message = st.text_area(
    "Message content",
    placeholder="Example: Congratulations! You have won a prize. Click here to claim...",
    height=170,
    label_visibility="collapsed"
)

analyse_button = st.button(
    "🔍  Analyse Message",
    type="primary"
)


# ---------------- ANALYSIS PROCESSING ----------------

if analyse_button:

    if not user_message.strip():

        st.warning("Please enter a message before analysing.")

    else:

        with st.spinner("ScamShield is analysing your message..."):

            result = run_agent(user_message)

        if result["status"] == "success":

            st.success("Analysis completed successfully!")

            risk = result["risk_level"]

            risk_classes = {
                "LOW": "risk-low",
                "MEDIUM": "risk-medium",
                "HIGH": "risk-high",
                "CRITICAL": "risk-critical"
            }

            risk_class = risk_classes.get(risk, "risk-medium")

            st.write("")

            # RISK ASSESSMENT

            st.markdown(
                f"""
                <div class="{risk_class}">
                    <div class="risk-label">OVERALL RISK ASSESSMENT</div>
                    <div class="risk-value">{risk}</div>
                    <p>Based on predefined Python detection rules.</p>
                </div>
                """,
                unsafe_allow_html=True
            )

            st.caption(
                "This is a heuristic assessment, not a verified "
                "probability of fraud."
            )

            st.write("")

            # DETECTION RESULTS

            st.markdown(
                '<div class="section-heading">🧠 Detection Intelligence</div>',
                unsafe_allow_html=True
            )

            findings = result["python_findings"]

            col1, col2 = st.columns(2)

            with col1:
                st.markdown('<div class="info-card">', unsafe_allow_html=True)
                st.metric("Detected indicators", len(findings))
                st.markdown('</div>', unsafe_allow_html=True)

            with col2:
                st.markdown('<div class="info-card">', unsafe_allow_html=True)
                st.metric(
                    "Unique categories",
                    len(set(item["category"] for item in findings))
                )
                st.markdown('</div>', unsafe_allow_html=True)

            with st.expander("View Python detection evidence", expanded=True):

                if findings:

                    for finding in findings:

                        category = finding["category"].replace(
                            "_", " "
                        ).title()

                        st.markdown(f"**{category}**")
                        st.code(finding["evidence"])

                else:
                    st.info("No suspicious patterns detected by current rules.")

            # GEMINI ANALYSIS

            st.markdown(
                '<div class="section-heading">🤖 Gemini AI Analysis</div>',
                unsafe_allow_html=True
            )

            with st.container(border=True):
                st.markdown(result["ai_analysis"])

            # SAFETY NOTICE

            st.info(
                "Safety reminder: Do not click suspicious links or "
                "share OTPs, passwords or banking information."
            )

            st.caption(
                "Automated assessments have limitations. "
                "No suspicious indicators does not guarantee safety."
            )

        else:

            st.error(result["message"])


# ---------------- FOOTER ----------------

st.markdown(
    """
    <div class="footer">
        🛡️ ScamShield | Stay Alert. Stay Safe.<br>
        AI-powered personal digital safety assistant
    </div>
    """,
    unsafe_allow_html=True
)
