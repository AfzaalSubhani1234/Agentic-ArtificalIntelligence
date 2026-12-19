
import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=api_key)

chat_history = []

system_instruction = """
You are an intelligent AI assistant.

1. Explain difficult topics in simple words.
2. Give practical examples.
3. Explain programming step by step.
4. Be friendly and professional.
5. Give accurate answers.
"""


def ask_ai(prompt):

    chat_history.append({
        "role": "user",
        "parts": [{"text": prompt}]
    })

    try:
        response = client.models.generate_content(
            model="gemini-3.8-flash",
            contents=chat_history,
            config={
                "system_instruction": system_instruction
            }
        )

        chat_history.append({
            "role": "model",
            "parts": [{"text": response.text}]
        })

        return response.text

    except Exception as e:
        chat_history.pop()
        return f"Something went wrong: {e}"


