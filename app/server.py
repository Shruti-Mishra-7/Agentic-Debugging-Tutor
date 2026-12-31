from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from app.ai_provider import get_debugging_analysis

app = FastAPI(
    title="Agentic Debugging Tutor",
    description="AI-powered debugging assistant API",
    version="1.0.0"
)


class DebugRequest(BaseModel):
    code: str
    error_message: str


class ErrorResponse(BaseModel):
    message: str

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
            status_code = 502,
            detail = ErrorResponse(
                message = "AI is temporarily unavailable. Please try again."
            ).model_dump()
        )

    return analysis