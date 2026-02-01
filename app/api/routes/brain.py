from fastapi import APIRouter
from datetime import datetime

from app.services.context_builder import build_day_context
from app.services.llm import generate_guidance

router = APIRouter()


@router.get("/brain/today")
def today_brain():
    context = build_day_context(datetime.now())

    guidance = generate_guidance(context)

    return {
        "context": context,
        "guidance": guidance,
        "mode": "ai" if "OPENAI_API_KEY" in __import__("os").environ else "rules",
    }
