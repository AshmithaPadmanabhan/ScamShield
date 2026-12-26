
import streamlit as st
from backend.agent import run_agent


# ==================================================
# 1. PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="ScamShield | Digital Safety",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==================================================
# 2. SESSION STATE
# ==================================================

if "analysis_result" not in st.session_state:
    st.session_state.analysis_result = None

if "analysed_message" not in st.session_state:
    st.session_state.analysed_message = ""


# ==================================================
# 3. CUSTOM CSS
# ==================================================

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background: #F4F7FC;
}

/* SIDEBAR */

[data-testid="stSidebar"] {
    background: #101B32;
}

[data-testid="stSidebar"] * {
    color: #F8FAFC;
}

.brand {
    font-size: 29px;
    font-weight: 800;
    letter-spacing: -1.2px;
}

.brand span {
    color: #60A5FA;
}

.sidebar-caption {
    color: #9CAFCB !important;
    font-size: 11px;
    letter-spacing: 1.8px;
}

.sidebar-section {
    color: #9CAFCB;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 1.5px;
    margin-top: 25px;
    margin-bottom: 12px;
}

.sidebar-status {
    background: #1B2B46;
    border: 1px solid #344761;
    border-radius: 10px;
    padding: 12px;
    margin-bottom: 10px;
    color: #F8FAFC;
    font-size: 13px;
}

.status-dot {
    color: #34D399;
    font-size: 15px;
    margin-right: 7px;
}

/* MAIN HEADER */

.main-title {
    font-size: 35px;
    font-weight: 800;
    color: #17233D;
    letter-spacing: -1.3px;
}

.subtitle {
    font-size: 14px;
    color: #718096;
    margin-bottom: 25px;
}

/* SECTION HEADINGS */

.section-title {
    font-size: 21px;
    font-weight: 750;
    color: #17233D;
}

/* INPUT */

.stTextArea textarea {
    background: white;
    border: 1px solid #DCE3EF;
    border-radius: 12px;
    font-size: 14px;
    color: #17233D;
}

/* BUTTON */

.stButton button {
    background: linear-gradient(90deg, #2563EB, #4F46E5);
    color: white;
    border: none;
    border-radius: 10px;
    padding: 11px 20px;
    font-weight: 700;
    min-height: 44px;
}

.stButton button:hover {
    background: #1D4ED8;
    color: white;
    border: none;
}

/* RISK CARD */

.risk-card {
    border-radius: 16px;
    padding: 24px;
    margin: 10px 0 18px 0;
}

.risk-low {
    background: #ECFDF5;
    border: 1px solid #A7F3D0;
}

.risk-medium {
    background: #FFFBEB;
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
    font-size: 11px;
    font-weight: 800;
    letter-spacing: 1.5px;
    color: #64748B;
}

.risk-value {
    font-size: 36px;
    font-weight: 800;
    color: #17233D;
    margin-top: 5px;
}

.risk-description {
    color: #475569;
    font-size: 13px;
    margin-top: 5px;
}

/* ASSESSMENT CARDS */

.assessment-card {
    background: white;
    border: 1px solid #E5EAF3;
    border-radius: 14px;
    padding: 20px;
    min-height: 135px;
}

.assessment-label {
    font-size: 12px;
    color: #64748B;
    font-weight: 700;
    letter-spacing: 1px;
}

.assessment-value {
    font-size: 27px;
    color: #17233D;
    font-weight: 800;
    margin-top: 10px;
}

.assessment-description {
    font-size: 12px;
    color: #718096;
    margin-top: 5px;
}

/* FOOTER */

.footer {
    text-align: center;
    color: #94A3B8;
    font-size: 12px;
    padding: 35px 10px;
}

/* DIVIDERS */

hr {
    border-color: #E2E8F0;
}

</style>
""", unsafe_allow_html=True)


# ==================================================
# 4. SIDEBAR
# ==================================================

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

    st.markdown(
        '<div class="sidebar-section">NAVIGATION</div>',
        unsafe_allow_html=True
    )

    st.markdown("🏠  Dashboard")
    st.markdown("🔍  Message Analysis")
    st.markdown("🔗  URL Security")
    st.markdown("📧  Email Security")

    st.divider()

    st.markdown(
        '<div class="sidebar-section">SYSTEM STATUS</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        """
        <div class="sidebar-status">
            <span class="status-dot">●</span>
            Python Detection Engine
            <br><small>Rule-based analysis available</small>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown(
        """
        <div class="sidebar-status">
            <span class="status-dot">●</span>
            Gemini Integration
            <br><small>Availability checked during analysis</small>
        </div>
        """,
        unsafe_allow_html=True
    )
    st.markdown(
    """
    <div class="sidebar-status">
        <span class="status-dot">●</span>
        Google Safe Browsing
        <br><small>Threat intelligence checked during analysis</small>
    </div>
    """,
    unsafe_allow_html=True
    )

    st.divider()

    st.markdown(
        '<div class="sidebar-section">ABOUT SCAMSHIELD</div>',
        unsafe_allow_html=True
    )

    st.caption(
        "An intelligent digital safety assistant "
        "that analyses suspicious messages and "
        "potential online threats."
    )


# ==================================================
# 5. MAIN HEADER
# ==================================================

st.markdown(
    '<div class="main-title">Security Dashboard</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Your personal intelligence centre '
    'for detecting suspicious messages and online threats.</div>',
    unsafe_allow_html=True
)


# ==================================================
# 6. MESSAGE ANALYSIS INPUT
# ==================================================

st.markdown(
    '<div class="section-title">🔍 Analyse a Message</div>',
    unsafe_allow_html=True
)

st.write(
    "Paste an SMS, email, job offer or suspicious message "
    "to examine its potential security risks."
)

with st.form("message_analysis_form"):

    user_message = st.text_area(
        "Message content",
        placeholder=(
            "Example: Congratulations! You have been selected "
            "for a job. Pay a registration fee immediately..."
        ),
        height=140,
        label_visibility="collapsed"
    )

    analyse_button = st.form_submit_button(
        "🔍  Analyse Message",
        use_container_width=True
    )


if analyse_button:

    if not user_message.strip():

        st.warning("Please enter a message before analysing.")

    else:

        with st.spinner(
            "Examining message patterns and potential threats..."
        ):

            result = run_agent(user_message)

        st.session_state.analysis_result = result
        st.session_state.analysed_message = user_message


# ==================================================
# 7. DISPLAY ANALYSIS RESULTS
# ==================================================

result = st.session_state.analysis_result

if result:

    if result["status"] == "error":

        st.error(result["message"])

    else:

        st.divider()

        # ------------------------------------------
        # OVERALL SECURITY ASSESSMENT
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

        risk_descriptions = {
            "LOW": "No major suspicious patterns were identified by the current rules.",
            "MEDIUM": "Some suspicious indicators require further attention.",
            "HIGH": "Strong suspicious indicators were identified. Exercise caution.",
            "CRITICAL": "Multiple serious indicators were identified. Avoid acting on the message."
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
                <div class="risk-description">
                    {risk_descriptions.get(risk, "Review the detected evidence carefully.")}
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

        st.caption(
            "This is a rule-based heuristic assessment, "
            "not a verified probability of fraud. LOW does not "
            "guarantee that a message is safe."
        )

        # ------------------------------------------
        # METRICS
        # ------------------------------------------

        st.markdown("#### Detection Statistics")

                
        col1, col2, col3, col4 = st.columns(4)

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

        with col4:
            st.metric(
                "Google Threat Matches",
                result.get("total_safe_browsing_threats", 0)
            )


        st.divider()

        # ------------------------------------------
        # PYTHON AND GEMINI COMPARISON
        # ------------------------------------------

        st.markdown(
            '<div class="section-title">🧠 Detection Intelligence</div>',
            unsafe_allow_html=True
        )

        col1, col2 = st.columns(2)

        with col1:

            st.markdown(
                f"""
                <div class="assessment-card">
                    <div class="assessment-label">
                        PYTHON DETECTION
                    </div>
                    <div class="assessment-value">
                        {risk}
                    </div>
                    <div class="assessment-description">
                        Rule-based pattern detection
                    </div>
                </div>
                """,
                unsafe_allow_html=True
            )

        with col2:

            if result["ai_analysis_available"]:

                gemini_level = result["gemini_risk_level"]

                gemini_description = (
                    "AI-based message interpretation"
                )

            else:

                gemini_level = "Unavailable"

                gemini_description = (
                    "AI analysis could not be completed"
                )

            st.markdown(
                f"""
                <div class="assessment-card">
                    <div class="assessment-label">
                        GEMINI AI
                    </div>
                    <div class="assessment-value">
                        {gemini_level}
                    </div>
                    <div class="assessment-description">
                        {gemini_description}
                    </div>
                </div>
                """,
                unsafe_allow_html=True
            )

        # Agreement or fallback

        if result["ai_analysis_available"]:

            if result["risk_assessment_agreement"]:

                st.success(
                    "Python and Gemini returned the same risk level."
                )

            else:

                st.warning(
                    "Python and Gemini returned different risk levels. "
                    "Review the evidence before deciding."
                )

            st.caption(
                "Matching assessments do not guarantee correctness."
            )

        else:

            st.warning(
                "Gemini AI is temporarily unavailable. "
                "Python detection has completed successfully."
            )

            with st.expander("Technical Details"):

                st.code(
                    result.get(
                        "gemini_error",
                        "No additional error information available."
                    ),
                    language="text"
                )

        st.divider()

        # ------------------------------------------
        # PYTHON EVIDENCE
        # ------------------------------------------

        st.markdown(
            '<div class="section-title">🔎 Detected Evidence</div>',
            unsafe_allow_html=True
        )

        findings = result["python_findings"]

        if findings:

            grouped_findings = {}

            for finding in findings:

                category = finding["category"].replace(
                    "_", " "
                ).title()

                grouped_findings.setdefault(
                    category, []
                ).append(finding["evidence"])

            for category, evidence_list in grouped_findings.items():

                with st.expander(
                    f"{category} ({len(evidence_list)})",
                    expanded=True
                ):

                    for evidence in evidence_list:

                        st.code(
                            evidence,
                            language="text"
                        )

        else:

            st.info(
                "No suspicious patterns were detected "
                "by the current Python rules."
            )

        st.divider()

        # ------------------------------------------
        # URL SECURITY
        # ------------------------------------------


        st.markdown(
            '<div class="section-title">🔗 URL Security</div>',
            unsafe_allow_html=True
        )

        url_findings = result["url_findings"]

        # Separate Python structural findings
        # from Google Safe Browsing findings.

        structural_findings = [
            finding for finding in url_findings
            if finding["category"] != "google_safe_browsing"
        ]

        safe_browsing_findings = result.get(
            "safe_browsing_findings", []
        )

        # ------------------------------------------
        # PYTHON URL ANALYSIS
        # ------------------------------------------

        st.markdown("#### Python URL Structure Analysis")

        if structural_findings:

            for finding in structural_findings:

                category = finding["category"].replace(
                    "_", " "
                ).title()

                st.warning(
                    f"**{category}** — {finding['evidence']}"
                )

        else:

            if result.get("safe_browsing_message") == (
                "No URLs were detected in this message."
            ):

                st.info("No URLs were detected in this message.")

            else:

                st.success(
                    "No suspicious URL structures were identified "
                    "by the current Python checks."
                )

        # ------------------------------------------
        # GOOGLE SAFE BROWSING
        # ------------------------------------------

        st.markdown("#### Google Safe Browsing Threat Intelligence")

        safe_status = result.get(
            "safe_browsing_status", "unavailable"
        )

        safe_message = result.get(
            "safe_browsing_message",
            "No Safe Browsing result is available."
        )

        if safe_status == "unavailable":

            st.warning(
                "Google Safe Browsing could not complete this check."
            )

            st.caption(safe_message)

        elif safe_browsing_findings:

            st.error(
                "Google Safe Browsing identified known threat matches. "
                "Avoid visiting these URLs."
            )

            for finding in safe_browsing_findings:

                with st.container(border=True):

                    st.markdown("**Detected URL**")

                    st.code(
                        finding["evidence"],
                        language="text"
                    )

                    st.markdown("**Threat Types**")

                    threat_types = finding.get(
                        "threat_types", []
                    )

                    for threat_type in threat_types:

                        st.markdown(
                            f"- `{threat_type}`"
                        )

                    st.caption(
                        "Source: Google Safe Browsing"
                    )

        else:

            st.info(
                "Google Safe Browsing found no matching known threats."
            )

            st.caption(
                safe_message
            )

        st.caption(
            "Important: No matching threats does not mean a URL is "
            "guaranteed safe. Structural checks and threat databases "
            "cannot detect every malicious website."
        )

        st.divider()


        # ------------------------------------------
        # GEMINI AI INSIGHTS
        # ------------------------------------------

        st.markdown(
            '<div class="section-title">🤖 AI Analysis & Insights</div>',
            unsafe_allow_html=True
        )

        if result["ai_analysis_available"]:

            ai = result["ai_analysis_structured"]

            # Summary

            st.markdown("#### Analysis Summary")

            st.write(ai["summary"])

            # AI indicators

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

            st.markdown("#### 🛡️ Recommended Actions")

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
                "AI-generated insights are unavailable because "
                "Gemini did not respond to this request."
            )

            st.markdown("#### General Safety Precautions")

            st.markdown(
                "- Do not pay unexpected registration or processing fees."
            )

            st.markdown(
                "- Never share OTPs, passwords, PINs or banking details."
            )

            st.markdown(
                "- Verify the sender or organisation independently."
            )

            st.markdown(
                "- Avoid clicking suspicious links or opening unknown attachments."
            )

            st.caption(
                "These are general precautions, not AI-generated "
                "recommendations for this particular message."
            )

        # ------------------------------------------
        # FINAL SAFETY NOTICE
        # ------------------------------------------

        st.divider()

        st.info(
            "ScamShield is an assistance tool, not a guarantee "
            "of security. Always independently verify suspicious "
            "messages and requests."
        )


# ==================================================
# 8. FOOTER
# ==================================================

st.markdown(
    """
    <div class="footer">
        🛡️ ScamShield | Stay Alert. Stay Safe.<br>
        Personal Digital Safety Agent
    </div>
    """,
    unsafe_allow_html=True
)
