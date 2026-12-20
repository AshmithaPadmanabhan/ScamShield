
import re


# Suspicious language patterns
PATTERNS = {
    "urgency": [
        r"\bimmediately\b",
        r"\bact now\b",
        r"\burgent\b",
        r"\bexpires today\b",
        r"\bwithin 24 hours\b",
        r"\blast chance\b",
        r"\baccount.*(?:blocked|suspended|expired)\b"
    ],

    "prize_or_reward": [
        r"\byou have won\b",
        r"\bcongratulations\b",
        r"\bclaim your prize\b",
        r"\bfree gift\b",
        r"\bcash prize\b",
        r"\breward points\b"
    ],

    "sensitive_information": [
        r"\botp\b",
        r"\bpassword\b",
        r"\bpin\b",
        r"\bcredit card\b",
        r"\bbank details\b",
        r"\baccount number\b"
    ],

    "payment_demand": [
        r"\bpay now\b",
        r"\bprocessing fee\b",
        r"\btransfer money\b",
        r"\bpayment required\b",
        r"\bsend money\b"
    ]
}


def detect_suspicious_patterns(message):

    findings = []

    for category, patterns in PATTERNS.items():

        for pattern in patterns:

            matches = re.finditer(
                pattern,
                message,
                re.IGNORECASE
            )

            for match in matches:
                findings.append({
                    "category": category,
                    "evidence": match.group()
                })

    # Extract URLs from the message
    urls = re.findall(
        r"https?://[^\s<>'\"]+|www\.[^\s<>'\"]+",
        message,
        re.IGNORECASE
    )

    for url in urls:
        findings.append({
            "category": "url_detected",
            "evidence": url
        })

    return findings
