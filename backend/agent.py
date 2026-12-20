
from backend.message_analyzer import analyze_message
from backend.detection_engine import detect_suspicious_patterns


def calculate_risk(findings):

    categories = {
        finding["category"]
        for finding in findings
    }

    has_sensitive_info = "sensitive_information" in categories
    has_payment = "payment_demand" in categories
    has_url = "url_detected" in categories
    has_prize = "prize_or_reward" in categories
    has_urgency = "urgency" in categories

    # Critical: sensitive information or payment combined with a URL
    if (has_sensitive_info or has_payment) and has_url:
        return "CRITICAL"

    # High: requests involving sensitive information or payment
    if has_sensitive_info or has_payment:
        return "HIGH"

    # High: prize claims combined with urgency
    if has_prize and has_urgency:
        return "HIGH"

    # Medium: URL or multiple suspicious categories
    if has_url or len(categories) >= 2:
        return "MEDIUM"

    # Low: one detected category or no detected patterns
    return "LOW"


def run_agent(user_message):

    if not user_message or not user_message.strip():
        return {
            "status": "error",
            "message": "Please enter a message to analyse."
        }

    try:
        # Step 1: Python detection
        raw_findings = detect_suspicious_patterns(user_message)

        # Step 2: Remove duplicate findings
        findings = []
        seen = set()

        for finding in raw_findings:
            key = (
                finding["category"],
                finding["evidence"].lower()
            )

            if key not in seen:
                seen.add(key)
                findings.append(finding)

        # Step 3: Rule-based risk assessment
        risk_level = calculate_risk(findings)

        # Step 4: Gemini contextual analysis
        ai_analysis = analyze_message(user_message)

        # Step 5: Combine results
        return {
            "status": "success",
            "message": user_message,
            "risk_level": risk_level,
            "python_findings": findings,
            "ai_analysis": ai_analysis
        }

    except Exception as error:
        return {
            "status": "error",
            "message": f"Analysis failed: {error}"
        }
