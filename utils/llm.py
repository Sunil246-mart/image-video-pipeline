from __future__ import annotations

import json
import os

from dotenv import load_dotenv
from google import genai

load_dotenv()


class GeminiClient:
    def __init__(self) -> None:
        api_key = os.getenv("GOOGLE_API_KEY")

        if not api_key:
            raise ValueError("GOOGLE_API_KEY not found.")

        self.client = genai.Client(api_key=api_key)

    def generate_text(self, prompt: str) -> str:
        response = self.client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt,
        )

        return response.text.strip()

    def generate_json(self, prompt: str) -> dict:
        response = self.generate_text(prompt)

        response = response.replace("```json", "")
        response = response.replace("```", "")
        response = response.strip()

        return json.loads(response)