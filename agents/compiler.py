from __future__ import annotations

from graph.state import CompileResult, PipelineState


def validate_script(script: str) -> tuple[bool, str]:

    required = [
        "AbsoluteFill",
        "Sequence",
        "export default",
    ]

    for item in required:

        if item not in script:

            return False, f"Missing {item}"

    return True, ""


def run(state: PipelineState) -> PipelineState:

    ok, error = validate_script(
        state.remotion_script
    )

    state.compile_result = CompileResult(
        success=ok,
        error=error if not ok else None,
    )

    return state