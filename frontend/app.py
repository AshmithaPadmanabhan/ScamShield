
import streamlit as st
from backend.agent import run_agent


st.set_page_config(
    page_title="ScamShield",
    page_icon="🛡️",
    layout="centered"
)

st.title("🛡️ ScamShield")
st.subheader("AI-Powered Personal Digital Safety Agent")

st.write(
    "Analyse suspicious messages and identify "
    "possible phishing attempts and online scams."
)

st.divider()

st.header("Message Analysis")

user_message = st.text_area(
    "Enter the suspicious message:",
    placeholder="Paste your SMS, email or suspicious message here...",
    height=180
)

if st.button("Analyse Message", type="primary"):

    if not user_message.strip():
        st.warning("Please enter a message before analysing.")

    else:
        with st.spinner("ScamShield is analysing your message..."):
            result = run_agent(user_message)

        if result["status"] == "success":

            st.success("Analysis completed!")

            # Risk assessment
            st.header("🚨 Risk Assessment")

            risk = result["risk_level"]

            risk_colors = {
                "LOW": "success",
                "MEDIUM": "warning",
                "HIGH": "error",
                "CRITICAL": "error"
            }

            if risk == "LOW":
                st.success(f"Risk Level: {risk}")
            elif risk == "MEDIUM":
                st.warning(f"Risk Level: {risk}")
            else:
                st.error(f"Risk Level: {risk}")

            st.caption(
                "Risk level is based on predefined Python detection "
                "rules, not a verified probability of fraud."
            )

            # Python detection
            st.divider()
            st.header("🔍 Python Detection Results")

            findings = result["python_findings"]

            if findings:
                for finding in findings:
                    st.markdown(
                        f"**{finding['category'].replace('_', ' ').title()}**"
                    )
                    st.code(finding["evidence"])
            else:
                st.info(
                    "No suspicious patterns were detected "
                    "by the current detection rules."
                )

            # Gemini analysis
            st.divider()
            st.header("🤖 AI Analysis")

            st.markdown(result["ai_analysis"])

            st.caption(
                "Automated analysis may not identify every scam. "
                "Absence of suspicious indicators does not guarantee safety."
            )

        else:
            st.error(result["message"])

st.divider()
st.caption("ScamShield | Stay Alert. Stay Safe.")
