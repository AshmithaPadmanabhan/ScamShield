
import re
import ipaddress
from urllib.parse import urlparse, unquote


# --------------------------------------------------
# 1. MESSAGE DETECTION PATTERNS
# --------------------------------------------------

PATTERNS = {

    "urgency": [
        r"\bimmediately\b",
        r"\bact now\b",
        r"\burgent\b",
        r"\bexpires today\b",
        r"\bwithin 24 hours\b",
        r"\blast chance\b",
        r"\baccount.{0,30}(?:blocked|suspended|expired)\b",
        r"\bfinal warning\b"
    ],

    
    "prize_or_reward": [
        r"\byou have won\b",
        r"\bclaim your prize\b",
        r"\bfree gift\b",
        r"\bcash prize\b",
        r"\breward points\b",
        r"\blottery winner\b",
        r"\bcongratulations.{0,50}(?:won|prize|reward|lottery|gift)\b"
    ],

    "sensitive_information": [
        r"\botp\b",
        r"\bpassword\b",
        r"\bpin\b",
        r"\bcredit card\b",
        r"\bbank details\b",
        r"\baccount number\b",
        r"\bcard details\b"
    ],

    "payment_demand": [
        r"\bpay now\b",
        r"\bprocessing fee\b",
        r"\btransfer money\b",
        r"\bpayment required\b",
        r"\bsend money\b",
        r"\bregistration fee\b",
        r"\bpay a fee\b"
    ],

    "banking_scam": [
        r"\bkyc\b",
        r"\bupdate your bank account\b",
        r"\bverify your bank account\b",
        r"\bbank account will be blocked\b",
        r"\bdebit card blocked\b",
        r"\bcredit card blocked\b"
    ],

    "job_scam": [
        r"\bwork from home\b",
        r"\bearn money daily\b",
        r"\bno experience required\b",
        r"\bjob registration fee\b",
        r"\bpay to get the job\b",
        r"\bguaranteed job\b",
        r"\bselected for (?:a|the) job\b",
        r"\bregistration fee\b",
        r"\bjob offer\b"
   ],

    "phishing": [
        r"\bclick here to login\b",
        r"\bverify your account\b",
        r"\bconfirm your password\b",
        r"\breset your password\b",
        r"\baccount verification required\b",
        r"\bclick the link to verify\b"
    ],

    "impersonation": [
        r"\bpretending to be\b",
        r"\bgovernment official\b",
        r"\bincome tax department\b",
        r"\bcustoms department\b",
        r"\bpolice department\b",
        r"\bofficial bank representative\b"
    ],

    "remote_access_request": [
        r"\binstall anydesk\b",
        r"\binstall teamviewer\b",
        r"\bremote access\b",
        r"\bshare your screen\b",
        r"\bdownload this support app\b"
    ]
}


# --------------------------------------------------
# 2. URL EXTRACTION
# --------------------------------------------------

def extract_urls(message):

    urls = re.findall(
        r"https?://[^\s<>\"']+|www\.[^\s<>\"']+",
        message,
        re.IGNORECASE
    )

    # Remove common punctuation at the end of URLs
    cleaned_urls = []

    for url in urls:
        url = url.rstrip(".,!?;:)]}")

        if url:
            cleaned_urls.append(url)

    return cleaned_urls


# --------------------------------------------------
# 3. MESSAGE PATTERN DETECTION
# --------------------------------------------------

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

    # Record URLs separately for further analysis
    urls = extract_urls(message)

    for url in urls:

        findings.append({
            "category": "url_detected",
            "evidence": url
        })

    return findings


# --------------------------------------------------
# 4. URL ANALYSIS
# --------------------------------------------------

def analyze_url(url):

    findings = []

    original_url = url

    # Add scheme for URLs beginning with www.
    if url.lower().startswith("www."):
        url = "http://" + url

    try:
        parsed = urlparse(url)
        hostname = parsed.hostname

    except ValueError:

        return [{
            "category": "invalid_url",
            "evidence": original_url
        }]

    if not hostname:

        return [{
            "category": "invalid_url",
            "evidence": original_url
        }]

    hostname = hostname.lower()

    # Check whether hostname is an IP address
    try:

        ipaddress.ip_address(hostname)

        findings.append({
            "category": "ip_address_url",
            "evidence": hostname
        })

    except ValueError:
        pass

    # Check insecure HTTP
    if parsed.scheme.lower() == "http":

        findings.append({
            "category": "insecure_http",
            "evidence": original_url
        })

    # Known URL shorteners
    shorteners = [
        "bit.ly",
        "tinyurl.com",
        "t.co",
        "is.gd",
        "cutt.ly",
        "rebrand.ly"
    ]

    if hostname in shorteners:

        findings.append({
            "category": "url_shortener",
            "evidence": hostname
        })

    # Check whether URL contains embedded credentials
    if parsed.username is not None or parsed.password is not None:

        findings.append({
            "category": "embedded_credentials",
            "evidence": parsed.netloc
        })

    # Check unusually long hostname
    if len(hostname) > 50:

        findings.append({
            "category": "long_hostname",
            "evidence": hostname
        })

    # Check internationalised/punycode hostname
    if "xn--" in hostname:

        findings.append({
            "category": "punycode_hostname",
            "evidence": hostname
        })

    # Check suspicious words in URL path/query
    url_content = unquote(
        parsed.path + " " + parsed.query
    ).lower()

    suspicious_url_words = [
        "login",
        "verify",
        "password",
        "account-update",
        "secure-update"
    ]

    for word in suspicious_url_words:

        if word in url_content:

            findings.append({
                "category": "suspicious_url_keyword",
                "evidence": word
            })

    return findings
