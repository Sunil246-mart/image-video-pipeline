from __future__ import annotations

from pathlib import Path

from graph.state import (
    ImageAnalysis,
    PipelineState,
    SelectedImage,
)
from services.llm_service import LLMService
from services.vision_service import VisionService


vision = VisionService()
llm = LLMService()


def analyze_image(image_path: Path) -> ImageAnalysis:

    prompt = f"""
You are an AI vision system.

Analyze this event image.

Return ONLY valid JSON.

Schema:

{{
    "image_name":"{image_path.name}",
    "description":"short description",
    "score":0.0,
    "tags":[]
}}

Rules:

score must be between 0 and 1.

description should be one sentence.

tags should contain 3 to 8 words.
"""

    return llm.analyze_image(
        image_path=image_path,
        prompt=prompt,
        schema=ImageAnalysis,
    )


def select_best_images(
    analyses: list[ImageAnalysis],
    limit: int = 12,
) -> list[SelectedImage]:

    ranked = sorted(
        analyses,
        key=lambda x: x.score,
        reverse=True,
    )

    selected = []

    for item in ranked[:limit]:

        selected.append(
            SelectedImage(
                image_name=item.image_name,
                score=item.score,
                reason=f"Vision score {item.score:.2f}",
            )
        )

    return selected


def run(state: PipelineState) -> PipelineState:

    MAX_IMAGES = 5   # Development
# MAX_IMAGES = None   # Final submission

    images = vision.load_images(state.image_folder)

    if MAX_IMAGES is not None:
        images = images[:MAX_IMAGES]

    analyses = []

    total = len(images)

    for index, image in enumerate(images, start=1):

        print(
            f"Analyzing {index}/{total} : {image.name}"
        )

        result = analyze_image(image)

        analyses.append(result)

    state.image_analysis = analyses

    state.selected_images = select_best_images(
        analyses
    )

    return state