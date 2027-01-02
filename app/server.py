
from typing import Literal

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from app.ai_provider import (
    get_debugging_analysis,
    get_follow_up_response
)


app = FastAPI(
    title="Agentic Debugging Tutor",
    description="AI-powered debugging assistant API",
    version="1.1.0"
)


class DebugRequest(BaseModel):
    code: str
    error_message: str


class ErrorResponse(BaseModel):
    message: str


class ChatMessage(BaseModel):
    role: Literal["user", "assistant"]
    content: str


class ChatRequest(BaseModel):
    code: str
    error_message: str
    analysis: dict[str, str]
    history: list[ChatMessage] = Field(default_factory=list)
    question: str


@app.get("/health")
def health_check():
    return {"status": "healthy"}


@app.post("/debug")
def debug(request: DebugRequest):
    analysis = get_debugging_analysis(
        request.code,
        request.error_message
    )

    if analysis is None:
        raise HTTPException(
            status_code=502,
            detail=ErrorResponse(
                message="AI is temporarily unavailable. Please try again."
            ).model_dump()
        )

    return analysis


@app.post("/chat")
def chat(request: ChatRequest):
    if not request.question.strip():
        raise HTTPException(
            status_code=400,
            detail="Question cannot be empty."
        )

    if len(request.question) > 2000:
        raise HTTPException(
            status_code=400,
            detail="Question exceeds the 2,000 character limit."
        )

    reply = get_follow_up_response(
        code=request.code,
        error_message=request.error_message,
        analysis=request.analysis,
        history=[
            message.model_dump()
            for message in request.history[-12:]
        ],
        question=request.question
    )

    if reply is None:
        raise HTTPException(
            status_code=502,
            detail=ErrorResponse(
                message="AI is temporarily unavailable. Please try again."
            ).model_dump()
        )

    return {"reply": reply}