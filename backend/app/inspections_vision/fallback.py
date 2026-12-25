import asyncio

from fastapi import HTTPException

from ..config import VISION_FALLBACK_MODELS, VISION_MODEL
from ..llm import complete

MAX_VISION_ROUNDS = 3
ROUND_PAUSE_SECONDS = 15


async def complete_vision(system_prompt: str, conversation: list, tools, principal) -> str:
    """Try the primary vision model, then free fallbacks on provider errors."""
    models = [model for model in (VISION_MODEL, *VISION_FALLBACK_MODELS) if model]
    last_error = HTTPException(503, 'Vision is not configured: set VISION_MODEL')
    for round_index in range(MAX_VISION_ROUNDS):
        for model in models:
            try:
                return await complete(system_prompt, conversation, tools=tools,
                                      principal=principal, model=model, timeout=45)
            except HTTPException as error:
                last_error = error
        if round_index < MAX_VISION_ROUNDS - 1:
            await asyncio.sleep(ROUND_PAUSE_SECONDS)
    raise last_error
