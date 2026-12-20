
from backend.message_analyzer import analyze_message
from backend.detection_engine import detect_suspicious_patterns


def run_agent(user_message):

    if not user_message or not user_message.strip():
        return {
            "status": "error",
            "message": "Please enter a message to analyse."
        }

    try:
        # Step 1: Detect suspicious patterns using Python
        findings = detect_suspicious_patterns(user_message)

        # Step 2: Analyse the message using Gemini
        ai_analysis = analyze_message(user_message)

        # Step 3: Combine both results
        return {
            "status": "success",
            "message": user_message,
            "python_findings": findings,
            "ai_analysis": ai_analysis
        }

    except Exception as error:
        return {
            "status": "error",
            "message": f"Analysis failed: {error}"
        }
