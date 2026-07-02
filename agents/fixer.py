from __future__ import annotations

from graph.state import PipelineState


def run(state: PipelineState) -> PipelineState:

    state.retry_count += 1

    script = state.remotion_script

    if "AbsoluteFill" not in script:

        script = (
            "import {AbsoluteFill} from 'remotion';\n"
            + script
        )

    if "Sequence" not in script:

        script = script.replace(
            "<AbsoluteFill>",
            "<AbsoluteFill>\n<Sequence from={0} durationInFrames={90}>",
        )

        script = script.replace(
            "</AbsoluteFill>",
            "</Sequence>\n</AbsoluteFill>",
        )

    state.remotion_script = script

    return state