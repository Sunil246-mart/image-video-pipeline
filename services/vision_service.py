from __future__ import annotations

from pathlib import Path
from typing import List


class VisionService:

    VALID_EXTENSIONS = {
        ".jpg",
        ".jpeg",
        ".png",
        ".webp",
    }

    def load_images(self, folder: str) -> List[Path]:

        folder = Path(folder)

        images = [
            file
            for file in sorted(folder.iterdir())
            if file.suffix.lower() in self.VALID_EXTENSIONS
        ]

        return images

    def batch_images(
        self,
        images: List[Path],
        batch_size: int = 8,
    ):

        batches = []

        for i in range(0, len(images), batch_size):

            batches.append(images[i:i + batch_size])

        return batches