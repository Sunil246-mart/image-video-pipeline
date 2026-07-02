from __future__ import annotations

import shutil
import subprocess
from pathlib import Path

from graph.state import PipelineState


ROOT = Path(__file__).resolve().parent.parent

REMOTION = ROOT / "remotion"
PUBLIC = REMOTION / "public"
SRC = REMOTION / "src"
VIDEO = SRC / "Video.tsx"
OUTPUT = REMOTION / "output"


def run(state: PipelineState) -> PipelineState:

    PUBLIC.mkdir(exist_ok=True)
    OUTPUT.mkdir(exist_ok=True)

    # Copy selected images
    for image in state.selected_images:

        source = Path(state.image_folder) / image.image_name

        if not source.exists():
            state.compile_result.success = False
            state.compile_result.error = f"Image not found: {source}"
            return state

        shutil.copy2(
            source,
            PUBLIC / image.image_name,
        )

    # Write generated Video.tsx
    VIDEO.write_text(
        state.remotion_script,
        encoding="utf-8",
    )

    output_video = OUTPUT / "final_video.mp4"

    command = (
        f'npx remotion render index.ts Video "{output_video}"'
    )

    result = subprocess.run(
        command,
        cwd=REMOTION,
        shell=True,
        capture_output=True,
        text=True,
    )

    if result.returncode == 0:

        state.compile_result.success = True
        state.compile_result.error = None
        state.output_video = str(output_video)

    else:

        state.compile_result.success = False

        state.compile_result.error = (
            f"STDOUT:\n{result.stdout}\n\n"
            f"STDERR:\n{result.stderr}"
        )

        state.output_video = None

    return state