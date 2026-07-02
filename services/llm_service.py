from __future__ import annotations

import os
import time
from pathlib import Path
from typing import Type, TypeVar

from dotenv import load_dotenv
from google import genai
from google.genai import types
from pydantic import BaseModel

load_dotenv()

T = TypeVar("T", bound=BaseModel)


class LLMService:

    def __init__(self):

        self.mock = os.getenv("MOCK_LLM", "false").lower() == "true"

        self.model = "gemini-2.5-flash"

        self.client = None

        if not self.mock:
            api_key = os.getenv("GOOGLE_API_KEY")

            if not api_key:
                raise RuntimeError("GOOGLE_API_KEY not found.")

            self.client = genai.Client(api_key=api_key)

    def generate_text(self, prompt: str) -> str:

        if self.mock:
            return "MOCK"

        response = self.client.models.generate_content(
            model=self.model,
            contents=prompt,
        )

        return response.text.strip()

    def generate_json(
        self,
        prompt: str,
        schema: Type[T],
        retries: int = 3,
    ) -> T:

        if self.mock:

            name = schema.__name__

            if name == "VideoIntent":
                return schema.model_validate(
                    {
                        "pacing": "slow",
                        "visual_style": "cinematic",
                        "caption_tone": "emotional",
                        "transition_style": "fade",
                        "duration": 30,
                    }
                )

            if name == "Storyboard":
                return schema.model_validate(
                    {
                        "scenes": [
                            {
                                "scene_number": 1,
                                "image_name": "image1.jpg",
                                "duration": 3,
                                "caption": "Beautiful memories",
                                "transition": "fade",
                            }
                        ]
                    }
                )

            raise RuntimeError(
                f"No mock implementation for {name}"
            )

        for attempt in range(retries):

            try:

                response = self.client.models.generate_content(
                    model=self.model,
                    contents=prompt,
                    config=types.GenerateContentConfig(
                        response_mime_type="application/json",
                    ),
                )

                return schema.model_validate_json(response.text)

            except Exception:

                if attempt == retries - 1:
                    raise

                time.sleep(2)

        raise RuntimeError("Generation failed.")

    def analyze_image(
        self,
        image_path: Path,
        schema: Type[T],
        prompt: str,
        retries: int = 3,
    ) -> T:

        if self.mock:

            return schema.model_validate(
                {
                    "image_name": image_path.name,
                    "description": "Mock image analysis",
                    "score": 0.90,
                    "tags": [
                        "people",
                        "event",
                        "portrait",
                    ],
                }
            )

        image = types.Part.from_bytes(
            data=image_path.read_bytes(),
            mime_type="image/jpeg",
        )

        for attempt in range(retries):

            try:

                response = self.client.models.generate_content(
                    model=self.model,
                    contents=[
                        image,
                        prompt,
                    ],
                    config=types.GenerateContentConfig(
                        response_mime_type="application/json",
                    ),
                )

                return schema.model_validate_json(response.text)

            except Exception:

                if attempt == retries - 1:
                    raise

                time.sleep(2)

        raise RuntimeError("Vision generation failed.")