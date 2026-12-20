
from backend.message_analyzer import analyze_message


def run_agent(user_message):

    if not user_message or not user_message.strip():
        return {
            "status": "error",
            "message": "Please enter a message to analyse."
        }

    try:
        analysis = analyze_message(user_message)

        return {
            "status": "success",
            "analysis": analysis
        }

    except Exception as error:
        return {
            "status": "error",
            "message": f"Analysis failed: {error}"
        }
