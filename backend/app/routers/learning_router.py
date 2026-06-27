from fastapi import APIRouter

from backend.app.models.learning_models import AIResponse, AskRequest, TopicRequest
from backend.app.services.learning_service import LearningService
router = APIRouter(tags=["Learning Assistant"])


@router.post("/explain", response_model=AIResponse)
def explain(request: TopicRequest):
    service = LearningService()
    result = service.explain_topic(request.topic)
    return AIResponse(result=result)


@router.post("/notes", response_model=AIResponse)
def notes(request: TopicRequest):
    service = LearningService()
    result = service.generate_notes(request.topic)
    return AIResponse(result=result)


@router.post("/summary", response_model=AIResponse)
def summary(request: TopicRequest):
    service = LearningService()
    result = service.generate_summary(request.topic)
    return AIResponse(result=result)


@router.post("/quiz", response_model=AIResponse)
def quiz(request: TopicRequest):
    service = LearningService()
    result = service.generate_quiz(request.topic)
    return AIResponse(result=result)


@router.post("/keypoints", response_model=AIResponse)
def keypoints(request: TopicRequest):
    service = LearningService()
    result = service.generate_keypoints(request.topic)
    return AIResponse(result=result)


@router.post("/ask", response_model=AIResponse)
def ask(request: AskRequest):
    service = LearningService()
    result = service.answer_question(request.topic, request.question)
    return AIResponse(result=result)