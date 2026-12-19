from fastapi import FastAPI

app=FastAPI(
    title="AI Email Assistant",
    description="An AI-powered email management application",
    version='1.0.0'
)

@app.get("/")
def home():
    return{
         "message": "AI Email Assistant Backend is Running",
        "status": "success"
    }