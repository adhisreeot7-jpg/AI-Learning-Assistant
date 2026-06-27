from pydantic import BaseModel, Field


class TopicRequest(BaseModel):
    topic: str = Field(..., min_length=2, description="Study topic entered by the user")


class AskRequest(BaseModel):
    topic: str = Field(..., min_length=2, description="Study topic")
    question: str = Field(..., min_length=2, description="Follow-up question")


class AIResponse(BaseModel):
    result: str