from fastapi import FastAPI

from backend.app.routers.learning_router import router as learning_router

app = FastAPI(
    title="AI Learning Assistant",
    description="An AI-powered learning assistant using Groq and Llama.",
    version="1.0.0",
)

app.include_router(learning_router)


@app.get("/")
def home():
    return {"message": "AI Learning Assistant API is running"}