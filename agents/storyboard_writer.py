from __future__ import annotations

from graph.state import (
    PipelineState,
    Storyboard,
    StoryboardScene,
)
from rag.retriever import Retriever
from services.llm_service import LLMService


llm = LLMService()
retriever = Retriever()


def run(state: PipelineState) -> PipelineState:
    """
    Generate a storyboard from the selected images.

    In MOCK mode, create the storyboard directly using the selected
    image names so the renderer receives valid image files.

    In REAL mode, ask Gemini to generate the storyboard.
    """

    # ---------------- MOCK MODE ----------------
    if llm.mock:

        scenes = []

        for i, image in enumerate(state.selected_images, start=1):

            scenes.append(
                StoryboardScene(
                    scene_number=i,
                    image_name=image.image_name,
                    duration=3.0,
                    caption=f"Scene {i}",
                    transition="fade",
                )
            )

        storyboard = Storyboard(scenes=scenes)

        state.storyboard_json = storyboard
        state.storyboard = storyboard.scenes

        return state

    # ---------------- REAL MODE ----------------

    style_docs = retriever.search(
        state.video_intent.visual_style
    )

    style_context = "\n\n".join(style_docs)

    image_list = "\n".join(
        image.image_name
        for image in state.selected_images
    )

    prompt = f"""
You are a professional video editor.

User Request

Pacing:
{state.video_intent.pacing}

Visual Style:
{state.video_intent.visual_style}

Caption Tone:
{state.video_intent.caption_tone}

Transition Style:
{state.video_intent.transition_style}

Available Images

{image_list}

Reference Material

{style_context}

Return ONLY JSON.

Schema

{{
  "scenes":[
    {{
      "scene_number":1,
      "image_name":"",
      "duration":3,
      "caption":"",
      "transition":""
    }}
  ]
}}

Rules

- Use ONLY the given image names.
- Use each image once.
- Duration between 2 and 5 seconds.
- Caption maximum 8 words.
- Use the requested transition style.
"""

    storyboard = llm.generate_json(
        prompt=prompt,
        schema=Storyboard,
    )

    state.storyboard_json = storyboard
    state.storyboard = storyboard.scenes

    return state