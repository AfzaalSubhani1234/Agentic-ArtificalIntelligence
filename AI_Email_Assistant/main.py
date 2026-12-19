
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from gemini_service import (
    ask_gemini,
    summarize_email,
    classify_email,
    detect_email_urgency
)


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
        max_length=5000
    )


# Request model for email operations
class EmailRequest(BaseModel):
    email_text: str = Field(
        min_length=1,
        max_length=10000
    )


# Home endpoint
@app.get("/")
def home():
    return {
        "message": "AI Email Assistant Backend is Running",
        "status": "success"
    }


# 1. General AI Assistant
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


# 2. Email Summarization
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


# 3. Email Classification
@app.post("/ai/classify")
def email_classification(request: EmailRequest):

    try:
        category = classify_email(request.email_text)

        return {
            "original_email": request.email_text,
            "category": category,
            "status": "success"
        }

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Email classification error: {str(e)}"
        )


# 4. Email Urgency Detection
@app.post("/ai/urgency")
def email_urgency(request: EmailRequest):

    try:
        urgency = detect_email_urgency(request.email_text)

        return {
            "original_email": request.email_text,
            "urgency": urgency,
            "status": "success"
        }

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Email urgency error: {str(e)}"
        )
