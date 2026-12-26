
import streamlit as st
from backend.agent import run_agent


# --------------------------------------------------
# 1. PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="ScamShield | Digital Safety",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)


# --------------------------------------------------
# 2. CUSTOM STYLING
# --------------------------------------------------

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background: #F4F7FC;
}

[data-testid="stSidebar"] {
    background: #111D35;
}

[data-testid="stSidebar"] * {
    color: white;
}

.brand {
    font-size: 28px;
    font-weight: 800;
    letter-spacing: -1px;
}

.brand span {
    color: #60A5FA;
}

.sidebar-caption {
    color: #A8B8D0 !important;
    font-size: 11px;
    letter-spacing: 1.5px;
}

.main-title {
    font-size: 36px;
    font-weight: 800;
    color: #17233D;
    letter-spacing: -1.5px;
}

.subtitle {
    color: #718096;
    font-size: 15px;
}

.section-title {
    font-size: 21px;
    font-weight: 700;
    color: #17233D;
}

.risk-card {
    border-radius: 15px;
    padding: 24px;
    margin: 12px 0;
}

.risk-low {
    background: #ECFDF5;
    border: 1px solid #A7F3D0;
}

.risk-medium {
    background: #FFF8E7;
    border: 1px solid #FDE68A;
}

.risk-high {
    background: #FFF1F0;
    border: 1px solid #FECACA;
}

.risk-critical {
    background: #FFE4E6;
    border: 1px solid #FDA4AF;
}

.risk-label {
    color: #64748B;
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 1px;
}

.risk-value {
    font-size: 34px;
    font-weight: 800;
    color: #17233D;
    margin-top: 5px;
}

.stTextArea textarea {
    background: white;
    border-radius: 12px;
    border: 1px solid #DCE3EF;
    font-size: 15px;
}

.stButton button {
    background: linear-gradient(90deg, #2563EB, #6366F1);
    color: white;
    border: none;
    border-radius: 10px;
    padding: 11px 20px;
    font-weight: 700;
    width: 100%;
}

.stButton button:hover {
    background: #1D4ED8;
    color: white;
}

.footer {
    text-align: center;
    color: #94A3B8;
    font-size: 12px;
    padding: 30px;
}

</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# 3. SESSION STATE
# --------------------------------------------------

if "analysis_result" not in st.session_state:
    st.session_state.analysis_result = None


# --------------------------------------------------
# 4. SIDEBAR
# --------------------------------------------------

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
    st.markdown("🏠 Dashboard")
    st.markdown("🔍 Message Analysis")
    st.markdown("🔗 URL Security")
    st.markdown("📧 Email Security")

    st.divider()

    st.markdown("### System Status")
    st.success("Python Detection Engine")

    st.caption(
        "Gemini AI availability is checked during analysis."
    )

    st.divider()

    st.markdown("### About ScamShield")

    st.caption(
        "An AI-powered digital safety assistant "
        "that analyses suspicious messages and "
        "potential online threats."
    )


# --------------------------------------------------
# 5. MAIN HEADER
# --------------------------------------------------

st.markdown(
    '<div class="main-title">Digital Safety Dashboard</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Analyse suspicious messages. '
    'Understand potential threats. Stay protected.</div>',
    unsafe_allow_html=True
)

st.write("")


# --------------------------------------------------
# 6. MESSAGE INPUT
# --------------------------------------------------

st.markdown(
    '<div class="section-title">🔍 Message Analysis</div>',
    unsafe_allow_html=True
)

st.write(
    "Enter an SMS, email, job offer or suspicious online message."
)

user_message = st.text_area(
    "Message",
    placeholder=(
        "Example: Congratulations! You have been selected "
        "for a job. Pay a registration fee immediately..."
    ),
    height=150,
    label_visibility="collapsed"
)

if st.button("🔍 Analyse Message", type="primary"):

    if not user_message.strip():

        st.warning("Please enter a message before analysing.")

    else:

        with st.spinner("ScamShield is analysing your message..."):

            result = run_agent(user_message)

        st.session_state.analysis_result = result


# --------------------------------------------------
# 7. DISPLAY RESULTS
# --------------------------------------------------

result = st.session_state.analysis_result

if result:

    if result["status"] == "error":

        st.error(result["message"])

    else:

        st.divider()

        # ------------------------------------------
        # 8. OVERALL RISK
        # ------------------------------------------

        st.markdown(
            '<div class="section-title">📊 Security Overview</div>',
            unsafe_allow_html=True
        )

        risk = result["risk_level"]

        risk_classes = {
            "LOW": "risk-low",
            "MEDIUM": "risk-medium",
            "HIGH": "risk-high",
            "CRITICAL": "risk-critical"
        }

        risk_class = risk_classes.get(
            risk, "risk-medium"
        )

        st.markdown(
            f"""
            <div class="risk-card {risk_class}">
                <div class="risk-label">
                    PYTHON OVERALL RISK ASSESSMENT
                </div>
                <div class="risk-value">{risk}</div>
                <p>
                    Based on predefined detection patterns
                    and risk-assessment rules.
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )

        st.caption(
            "This is a heuristic assessment, not a verified "
            "probability of fraud. LOW does not guarantee safety."
        )

        # ------------------------------------------
        # 9. METRICS
        # ------------------------------------------

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric(
                "Message Indicators",
                result["total_message_indicators"]
            )

        with col2:
            st.metric(
                "URL Indicators",
                result["total_url_indicators"]
            )

        with col3:
            st.metric(
                "Detection Categories",
                len(result["detected_categories"])
            )

        st.divider()

        # ------------------------------------------
        # 10. PYTHON VS GEMINI
        # ------------------------------------------

        st.markdown(
            '<div class="section-title">🧠 Detection Intelligence</div>',
            unsafe_allow_html=True
        )

        col1, col2 = st.columns(2)

        with col1:

            st.markdown("#### Python Detection")

            st.subheader(result["risk_level"])

            st.caption(
                "Rule-based detection engine"
            )

        with col2:

            st.markdown("#### Gemini AI")

            if result["ai_analysis_available"]:

                st.subheader(
                    result["gemini_risk_level"]
                )

                st.caption(
                    "AI-based message interpretation"
                )

            else:

                st.subheader("Unavailable")

                st.caption(
                    "Gemini could not complete this analysis."
                )

        # Agreement status

        if result["ai_analysis_available"]:

            if result["risk_assessment_agreement"]:

                st.success(
                    "Python and Gemini returned the same risk level."
                )

            else:

                st.warning(
                    "Python and Gemini returned different risk levels. "
                    "Review the evidence carefully."
                )

            st.caption(
                "Agreement does not establish correctness."
            )

        else:

            st.warning(
                "Gemini AI is temporarily unavailable. "
                "The Python detection results are still available."
            )

            st.caption(
                "Technical detail: " +
                str(result["gemini_error"])
            )

        st.divider()

        # ------------------------------------------
        # 11. PYTHON EVIDENCE
        # ------------------------------------------

        st.markdown(
            '<div class="section-title">🔎 Suspicious Evidence</div>',
            unsafe_allow_html=True
        )

        findings = result["python_findings"]

        with st.expander(
            "View Python detection evidence",
            expanded=True
        ):

            if findings:

                for finding in findings:

                    category = finding["category"].replace(
                        "_", " "
                    ).title()

                    st.markdown(f"**{category}**")

                    st.code(
                        finding["evidence"],
                        language="text"
                    )

            else:

                st.info(
                    "No suspicious patterns were detected "
                    "by the current Python rules."
                )

        # ------------------------------------------
        # 12. URL SECURITY
        # ------------------------------------------

        st.markdown(
            '<div class="section-title">🔗 URL Security Analysis</div>',
            unsafe_allow_html=True
        )

        url_findings = result["url_findings"]

        if url_findings:

            for finding in url_findings:

                category = finding["category"].replace(
                    "_", " "
                ).title()

                st.warning(
                    f"**{category}** — {finding['evidence']}"
                )

        else:

            st.info(
                "No URL security indicators were detected. "
                "This does not establish that a link is safe."
            )

        st.caption(
            "Current URL analysis checks URL structure only. "
            "It does not open websites or verify them against "
            "external threat-intelligence databases."
        )

        st.divider()

        # ------------------------------------------
        # 13. GEMINI RESULTS
        # ------------------------------------------

        st.markdown(
            '<div class="section-title">🤖 Gemini AI Analysis</div>',
            unsafe_allow_html=True
        )

        if result["ai_analysis_available"]:

            ai = result["ai_analysis_structured"]

            st.markdown("#### Summary")

            st.write(ai["summary"])

            st.markdown("#### AI-Identified Indicators")

            if ai["indicators"]:

                for item in ai["indicators"]:

                    with st.container(border=True):

                        st.markdown(
                            f"**{item['category']}**"
                        )

                        st.markdown(
                            f"Evidence: {item['evidence']}"
                        )

                        st.write(
                            item["explanation"]
                        )

            else:

                st.info(
                    "Gemini did not identify specific "
                    "suspicious indicators."
                )

            # Recommendations

            st.markdown("#### Recommended Actions")

            for recommendation in ai["recommendations"]:

                st.markdown(
                    f"- {recommendation}"
                )

            # Limitations

            with st.expander("Analysis Limitations"):

                for limitation in ai["limitations"]:

                    st.markdown(
                        f"- {limitation}"
                    )

        else:

            st.info(
                "AI-generated explanations and recommendations "
                "are unavailable for this analysis because "
                "Gemini did not respond."
            )

            st.markdown("#### General Safety Recommendations")

            st.markdown(
                "- Do not pay unexpected registration or processing fees."
            )

            st.markdown(
                "- Do not share OTPs, passwords, PINs or banking details."
            )

            st.markdown(
                "- Verify the sender or organisation independently."
            )

            st.markdown(
                "- Avoid opening suspicious links or attachments."
            )

            st.caption(
                "These are general precautions, not Gemini-generated "
                "recommendations for this particular message."
            )

        # ------------------------------------------
        # 14. SAFETY NOTICE
        # ------------------------------------------

        st.divider()

        st.info(
            "Stay alert: Automated assessments have limitations. "
            "Always verify suspicious requests independently."
        )


# --------------------------------------------------
# 15. FOOTER
# --------------------------------------------------

st.markdown(
    """
    <div class="footer">
        🛡️ ScamShield | Stay Alert. Stay Safe.<br>
        AI-powered personal digital safety assistant
    </div>
    """,
    unsafe_allow_html=True
)
