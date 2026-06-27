from fastapi import HTTPException
from groq import Groq

from backend.app.utils.config import settings


class GroqService:
    def __init__(self):
        if not settings.GROQ_API_KEY or settings.GROQ_API_KEY == "your_actual_groq_api_key_here":
            raise HTTPException(
                status_code=500,
                detail="Groq API key is missing. Please add it to the .env file.",
            )

        self.client = Groq(api_key=settings.GROQ_API_KEY)

    def generate_response(self, prompt: str) -> str:
        try:
            response = self.client.chat.completions.create(
                model=settings.GROQ_MODEL,
                messages=[
                    {
                        "role": "system",
                        "content": "You are a helpful AI learning assistant for students.",
                    },
                    {
                        "role": "user",
                        "content": prompt,
                    },
                ],
                temperature=0.5,
                max_tokens=1200,
            )

            return response.choices[0].message.content

        except Exception as error:
            raise HTTPException(
                status_code=500,
                detail=f"Groq API error: {str(error)}",
            )