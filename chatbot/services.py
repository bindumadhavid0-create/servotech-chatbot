import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

with open(
    os.path.join(BASE_DIR, "company_data.txt"),
    "r",
    encoding="utf-8"
) as file:
    COMPANY_DATA = file.read()


def get_chatbot_response(user_message):
    prompt = f"""
You are Servotech AI chatbot.

Use only this company data:

{COMPANY_DATA}

User question:
{user_message}

If answer unavailable say:
Sorry, I don't have information about that.
"""

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    return response.text