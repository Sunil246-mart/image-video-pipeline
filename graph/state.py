from __future__ import annotations

from typing import Any, Dict, List, Optional

from pydantic import BaseModel, Field


class VideoIntent(BaseModel):
    pacing: str = ""
    visual_style: str = ""
    caption_tone: str = ""
    transition_style: str = ""
    duration: int = 30


class ImageAnalysis(BaseModel):
    image_name: str
    description: str
    score: float
    tags: List[str] = Field(default_factory=list)


class SelectedImage(BaseModel):
    image_name: str
    score: float
    reason: str


class StoryboardScene(BaseModel):
    scene_number: int
    image_name: str
    duration: float
    caption: str
    transition: str


class Storyboard(BaseModel):
    scenes: List[StoryboardScene]


class CompileResult(BaseModel):
    success: bool = False
    error: Optional[str] = None


class PipelineState(BaseModel):
    # User Input
    user_prompt: str
    image_folder: str

    # Parsed Intent
    video_intent: Optional[VideoIntent] = None

    # Vision Output
    image_analysis: List[ImageAnalysis] = Field(default_factory=list)

    # Selected Images
    selected_images: List[SelectedImage] = Field(default_factory=list)

    # Storyboard
    storyboard: List[StoryboardScene] = Field(default_factory=list)

    storyboard_json: Optional[Storyboard] = None

    # Generated Remotion Script
    remotion_script: str = ""

    # Compiler Result
    compile_result: CompileResult = Field(
        default_factory=CompileResult
    )

    # Retry Logic
    retry_count: int = 0

    max_retries: int = 3

    # Final Output
    output_video: Optional[str] = None

    # Extra Data
    metadata: Dict[str, Any] = Field(
        default_factory=dict
    )