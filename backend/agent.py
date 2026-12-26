
from backend.message_analyzer import analyze_message

from backend.detection_engine import (
    detect_suspicious_patterns,
    extract_urls,
    analyze_url
)

from backend.url_threat_checker import check_urls


# --------------------------------------------------
# 1. RISK ASSESSMENT
# --------------------------------------------------

def calculate_risk(findings, url_findings):

    categories = {
        item["category"] for item in findings
    }

    url_categories = {
        item["category"] for item in url_findings
    }

    strong_categories = {
        "banking_scam",
        "job_scam",
        "phishing",
        "impersonation",
        "remote_access_request"
    }

    url_warning_categories = {
        "ip_address_url",
        "url_shortener",
        "embedded_credentials",
        "punycode_hostname",
        "long_hostname",
        "invalid_url",
        "google_safe_browsing"
    }

    has_sensitive_info = (
        "sensitive_information" in categories
    )

    has_payment = (
        "payment_demand" in categories
    )

    has_urgency = (
        "urgency" in categories
    )

    has_prize = (
        "prize_or_reward" in categories
    )

    strong_count = len(
        categories & strong_categories
    )

    has_url_warning = bool(
        url_categories & url_warning_categories
    )

    google_threat_found = (
        "google_safe_browsing" in url_categories
    )

    if has_sensitive_info and (
        strong_count >= 1 or has_url_warning
    ):
        return "CRITICAL"

    if google_threat_found:
        return "HIGH"

    if has_payment and (
        strong_count >= 1 or has_urgency
    ):
        return "HIGH"

    if has_sensitive_info or has_payment:
        return "HIGH"

    if strong_count >= 2:
        return "HIGH"

    if strong_count >= 1 and (
        has_urgency or has_prize
    ):
        return "HIGH"

    if has_prize and has_urgency:
        return "HIGH"

    if strong_count >= 1 or has_url_warning:
        return "MEDIUM"

    if has_urgency or has_prize:
        return "MEDIUM"

    if len(categories) >= 2:
        return "MEDIUM"

    return "LOW"


# --------------------------------------------------
# 2. REMOVE DUPLICATE FINDINGS
# --------------------------------------------------

def remove_duplicates(findings):

    unique_findings = []
    seen = set()

    for finding in findings:

        key = (
            finding["category"],
            finding["evidence"].lower()
        )

        if key not in seen:
            seen.add(key)
            unique_findings.append(finding)

    return unique_findings


# --------------------------------------------------
# 3. MAIN AI AGENT
# --------------------------------------------------

def run_agent(user_message):

    if not user_message or not user_message.strip():

        return {
            "status": "error",
            "message": "Please enter a message to analyse."
        }

    # ----------------------------------------------
    # STEP 1: PYTHON DETECTION
    # ----------------------------------------------

    try:

        raw_findings = detect_suspicious_patterns(
            user_message
        )

        findings = remove_duplicates(raw_findings)

        # Extract URLs
        urls = extract_urls(user_message)

        # Existing Python URL analysis
        url_findings = []

        for url in urls:

            url_findings.extend(
                analyze_url(url)
            )

        url_findings = remove_duplicates(
            url_findings
        )

    except Exception as error:

        return {
            "status": "error",
            "message": f"Python detection failed: {error}"
        }

    # ----------------------------------------------
    # STEP 2: GOOGLE SAFE BROWSING
    # ----------------------------------------------

    safe_browsing_result = {
        "status": "unavailable",
        "threats": [],
        "message": "Safe Browsing check was not completed."
    }

    safe_browsing_findings = []

    if urls:

        try:

            safe_browsing_result = check_urls(urls)

            # Convert Google's threat results
            # into ScamShield findings.

            if safe_browsing_result["status"] == "success":

                for threat in safe_browsing_result.get(
                    "threats", []
                ):

                    safe_browsing_findings.append({

                        "category": "google_safe_browsing",

                        "evidence": threat.get(
                            "url", "Unknown URL"
                        ),

                        "threat_types": threat.get(
                            "threatTypes", []
                        ),

                        "source": "Google Safe Browsing"

                    })

        except Exception as error:

            safe_browsing_result = {
                "status": "unavailable",
                "threats": [],
                "message": "Google Safe Browsing could not be reached.",
                "error": str(error)
            }

    else:

        safe_browsing_result = {
            "status": "success",
            "threats": [],
            "message": "No URLs were detected in this message."
        }

    # Add Google findings to URL findings
    url_findings.extend(safe_browsing_findings)

    url_findings = remove_duplicates(url_findings)

    # ----------------------------------------------
    # STEP 3: CALCULATE PYTHON RISK
    # ----------------------------------------------

    risk_level = calculate_risk(
        findings,
        url_findings
    )

    # ----------------------------------------------
    # STEP 4: GEMINI AI ANALYSIS
    # ----------------------------------------------

    ai_analysis_structured = None
    gemini_error = None

    try:

        ai_analysis_structured = analyze_message(
            user_message
        )

    except Exception as error:

        gemini_error = str(error)

    # ----------------------------------------------
    # STEP 5: PROCESS GEMINI RESULT
    # ----------------------------------------------

    if ai_analysis_structured is not None:

        gemini_risk_level = (
            ai_analysis_structured["risk_level"]
        )

        risk_agreement = (
            risk_level == gemini_risk_level
        )

        ai_analysis = f"""
### SUMMARY

{ai_analysis_structured["summary"]}

### GEMINI RISK ASSESSMENT

{gemini_risk_level}

### SUSPICIOUS INDICATORS

""" + "\n".join(
            f"- **{item['category']}**: "
            f"{item['evidence']} — {item['explanation']}"
            for item in ai_analysis_structured["indicators"]
        ) + """

### RECOMMENDED ACTIONS

""" + "\n".join(
            f"- {item}"
            for item in ai_analysis_structured["recommendations"]
        ) + """

### LIMITATIONS

""" + "\n".join(
            f"- {item}"
            for item in ai_analysis_structured["limitations"]
        )

    else:

        gemini_risk_level = None
        risk_agreement = None
        ai_analysis = None

    # ----------------------------------------------
    # STEP 6: RETURN ANALYSIS
    # ----------------------------------------------

    return {

        "status": "success",

        "message": user_message,

        # Python assessment
        "risk_level": risk_level,

        "python_findings": findings,

        "url_findings": url_findings,

        # Google Safe Browsing assessment
        "safe_browsing_status": (
            safe_browsing_result["status"]
        ),

        "safe_browsing_message": (
            safe_browsing_result["message"]
        ),

        "safe_browsing_findings": (
            safe_browsing_findings
        ),

        "total_safe_browsing_threats": len(
            safe_browsing_findings
        ),

        # Gemini assessment
        "ai_analysis_available": (
            ai_analysis_structured is not None
        ),

        "ai_analysis": ai_analysis,

        "ai_analysis_structured": (
            ai_analysis_structured
        ),

        "gemini_risk_level": gemini_risk_level,

        "gemini_error": gemini_error,

        "risk_assessment_agreement": risk_agreement,

        # Statistics
        "total_message_indicators": len(findings),

        "total_url_indicators": len(url_findings),

        "detected_categories": sorted({
            item["category"]
            for item in findings
        })

    }
