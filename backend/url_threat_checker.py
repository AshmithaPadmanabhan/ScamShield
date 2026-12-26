
import os
import requests
from dotenv import load_dotenv

# Load API keys from the project's .env file
load_dotenv()

SAFE_BROWSING_API_KEY = os.getenv("SAFE_BROWSING_API_KEY")

SAFE_BROWSING_URL = (
    "https://safebrowsing.googleapis.com/v5/urls:search"
)


def check_urls(urls):
    """
    Check a list of URLs against Google's Safe Browsing database.
    """

    if not urls:
        return {
            "status": "success",
            "threats": [],
            "message": "No URLs were provided."
        }

    if not SAFE_BROWSING_API_KEY:
        return {
            "status": "unavailable",
            "threats": [],
            "message": "Safe Browsing API key is missing."
        }

    # Google allows a maximum of 50 URLs per request.
    urls = urls[:50]

    params = {
        "key": SAFE_BROWSING_API_KEY,
        "urls": urls,
        "alt": "json"
    }

    try:
        response = requests.get(
            SAFE_BROWSING_URL,
            params=params,
            timeout=15
        )

        response.raise_for_status()

        data = response.json()

        threats = data.get("threats", [])

        if threats:
            return {
                "status": "success",
                "threats": threats,
                "message": "Potential threats were found by Google Safe Browsing."
            }

        return {
            "status": "success",
            "threats": [],
            "message": "No matching threats were found in Google's database."
        }

    except requests.exceptions.Timeout:
        return {
            "status": "unavailable",
            "threats": [],
            "message": "Google Safe Browsing request timed out."
        }

    except requests.exceptions.RequestException as error:
        return {
            "status": "unavailable",
            "threats": [],
            "message": "Google Safe Browsing service could not be reached.",
            "error": str(error)
        }

    except ValueError:
        return {
            "status": "unavailable",
            "threats": [],
            "message": "Google returned an invalid response."
        }
