
from backend.message_analyzer import analyze_message

from backend.detection_engine import (
    detect_suspicious_patterns,
    extract_urls,
    analyze_url
)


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

    # Critical indicators
    critical_categories = {
        "sensitive_information",
        "payment_demand"
    }

    # Strong suspicious indicators
    strong_categories = {
        "banking_scam",
        "job_scam",
        "phishing",
        "impersonation",
        "remote_access_request"
    }

    # Structural URL warning indicators
    url_warning_categories = {
        "ip_address_url",
        "url_shortener",
        "embedded_credentials",
        "punycode_hostname",
        "long_hostname",
        "invalid_url"
    }

    critical_count = len(categories & critical_categories)
    strong_count = len(categories & strong_categories)

    has_urgency = "urgency" in categories
    has_prize = "prize_or_reward" in categories
    has_url_warning = bool(url_categories & url_warning_categories)

    # CRITICAL
    if critical_count >= 2:
        return "CRITICAL"

    if critical_count >= 1 and (
        strong_count >= 1 or has_url_warning
    ):
        return "CRITICAL"

    # HIGH
    if critical_count >= 1:
        return "HIGH"

    if strong_count >= 2:
        return "HIGH"

    if strong_count >= 1 and (has_urgency or has_prize):
        return "HIGH"

    if has_prize and has_urgency:
        return "HIGH"

    # MEDIUM
    if strong_count >= 1 or has_url_warning:
        return "MEDIUM"

    if has_urgency or has_prize:
        return "MEDIUM"

    if len(categories) >= 2:
        return "MEDIUM"

    # LOW means no strong indicators were found.
    # It does NOT guarantee that the message is safe.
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

    try:

        # Step 1: Detect suspicious message patterns
        raw_findings = detect_suspicious_patterns(user_message)

        findings = remove_duplicates(raw_findings)

        # Step 2: Extract URLs
        urls = extract_urls(user_message)

        # Step 3: Analyse each URL
        url_findings = []

        for url in urls:

            url_findings.extend(analyze_url(url))

        url_findings = remove_duplicates(url_findings)

        # Step 4: Calculate risk
        risk_level = calculate_risk(
            findings,
            url_findings
        )

        # Step 5: Gemini AI analysis
        ai_analysis = analyze_message(user_message)

        # Step 6: Return structured result
        return {

            "status": "success",

            "message": user_message,

            "risk_level": risk_level,

            "python_findings": findings,

            "url_findings": url_findings,

            "ai_analysis": ai_analysis,

            "total_message_indicators": len(findings),

            "total_url_indicators": len(url_findings),

            "detected_categories": sorted({
                item["category"]
                for item in findings
            })

        }

    except Exception as error:

        return {
            "status": "error",
            "message": f"Analysis failed: {error}"
        }
