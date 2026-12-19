
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from gemini_service import ask_gemini, summarize_email


# Create FastAPI application
app = FastAPI(
    title="AI Email Assistant",
    description="An AI-powered email management application",
    version="1.0.0"
)


# Request model for general AI messages
class ChatRequest(BaseModel):
    message: str = Field(
        min_length=1,
        max_length=5000,
        description="Enter your message"
    )


# Request model for email summarization
class EmailRequest(BaseModel):
    email_text: str = Field(
        min_length=1,
        max_length=10000,
        description="Enter the email content to summarize"
    )


# Home endpoint
@app.get("/")
def home():
    return {
        "message": "AI Email Assistant Backend is Running",
        "status": "success"
    }


# General AI assistant endpoint
@app.post("/ai/test")
def test_gemini(request: ChatRequest):

    try:
        response = ask_gemini(request.message)

        return {
            "user_message": request.message,
            "ai_response": response,
            "status": "success"
        }

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Gemini API error: {str(e)}"
        )


# Email summarization endpoint
@app.post("/ai/summarize")
def email_summarization(request: EmailRequest):

    try:
        summary = summarize_email(request.email_text)

        return {
            "original_email": request.email_text,
            "summary": summary,
            "status": "success"
        }

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Email summarization error: {str(e)}"
        )

