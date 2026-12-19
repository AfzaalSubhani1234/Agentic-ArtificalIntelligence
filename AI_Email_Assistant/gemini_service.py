
import os
from dotenv import load_dotenv
from google import genai

# Load environment variables
load_dotenv()

# Get Gemini API key
api_key = os.getenv("GEMINI_API_KEY")

# Validate API key
if not api_key:
    raise ValueError("GEMINI_API_KEY is missing from .env")

# Create Gemini client
client = genai.Client(api_key=api_key)


# AI Email Assistant Instructions
SYSTEM_PROMPT = """
You are a professional AI Email Assistant.

Your responsibilities:
1. Help users understand their emails.
2. Write professional email replies.
3. Improve grammar and sentence structure.
4. Summarize long emails.
5. Use polite and professional language.
6. Keep responses clear and easy to understand.
7. Never invent email details that the user has not provided.
"""


# 1. General AI Assistant
def ask_gemini(prompt: str):

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=f"""
{SYSTEM_PROMPT}

User Message:
{prompt}
"""
    )

    return response.text


# 2. Email Summarization
def summarize_email(email_text: str):

    prompt = f"""
Summarize the following email.

Requirements:
1. Explain the main purpose.
2. Identify important information.
3. Mention deadlines or requested actions.
4. Keep the summary short and clear.

Email:
{email_text}
"""

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=f"{SYSTEM_PROMPT}\n\n{prompt}"
    )

    return response.text


# 3. Email Classification
def classify_email(email_text: str):

    prompt = f"""
Classify the following email into exactly one category:

- Work
- Personal
- Finance
- Education
- Promotion
- Spam
- Other

Return only the category name.

Email:
{email_text}
"""

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=f"{SYSTEM_PROMPT}\n\n{prompt}"
    )

    return response.text.strip()


# 4. Email Urgency Detection
def detect_email_urgency(email_text: str):

    prompt = f"""
Analyze the urgency of this email.

Choose exactly one level:

- High
- Medium
- Low

Guidelines:

High: Immediate action, urgent deadlines,
critical problems, or time-sensitive requests.

Medium: Important requests or upcoming deadlines
that need attention soon.

Low: General information, newsletters,
or emails requiring no immediate action.

Return only the urgency level.

Email:
{email_text}
"""

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=f"{SYSTEM_PROMPT}\n\n{prompt}"
    )

    return response.text.strip()
