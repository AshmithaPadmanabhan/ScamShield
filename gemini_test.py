
import os
from dotenv import load_dotenv
from google import genai

# Load environment variables
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key not found!")

# Create Gemini client
client = genai.Client(api_key=api_key)

print("Connecting to Gemini...")

# Send a request to Gemini
response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents="Explain what a phishing message is in simple English."
)

# Display the response
print("\nGemini Response:")
print(response.text)
