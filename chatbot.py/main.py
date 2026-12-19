
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from chatbot import ask_ai

app = FastAPI(
    title="AI Assistant API",
    description="Gemini-powered AI Assistant",
    version="1.0.0"
)


class ChatRequest(BaseModel):
    message: str
    session_id: str


@app.get("/")
def home():
    return {
        "message": "AI Assistant Backend is Running"
    }


@app.post("/chat")
def chatbot(request: ChatRequest):

    if not request.message.strip():
        raise HTTPException(
            status_code=400,
            detail="Message cannot be empty"
        )

    answer = ask_ai(
        request.message,
        request.session_id
    )

    return {
        "session_id": request.session_id,
        "question": request.message,
        "answer": answer
    }
