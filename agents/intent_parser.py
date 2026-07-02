from __future__ import annotations

from graph.state import (
    PipelineState,
    VideoIntent,
)
from services.llm_service import LLMService


client = LLMService()


def run(state: PipelineState) -> PipelineState:

    prompt = f"""
You are an expert video editor.

Convert the user's request into JSON.

Return ONLY valid JSON.

User Request:
{state.user_prompt}

Schema:

{{
    "pacing":"",
    "visual_style":"",
    "caption_tone":"",
    "transition_style":"",
    "duration":30
}}
"""

    state.video_intent = client.generate_json(
        prompt=prompt,
        schema=VideoIntent,
    )

    return state