from __future__ import annotations

from graph.state import PipelineState

FPS = 30


def run(state: PipelineState) -> PipelineState:

    lines = []

    lines.append(
        'import { AbsoluteFill, Img, Sequence, staticFile } from "remotion";'
    )
    lines.append("")

    lines.append("export default function Video() {")
    lines.append("  return (")
    lines.append(
        "    <AbsoluteFill style={{ backgroundColor: 'black' }}>"
    )

    current_frame = 0

    for scene in state.storyboard:

        frames = max(1, int(scene.duration * FPS))

        lines.append(
            f"      <Sequence from={{{current_frame}}} durationInFrames={{{frames}}}>"
        )

        lines.append("        <AbsoluteFill>")

        lines.append(
            f'          <Img src={{staticFile("{scene.image_name}")}}'
        )

        lines.append("            style={{")
        lines.append('              width: "100%",')
        lines.append('              height: "100%",')
        lines.append('              objectFit: "cover",')
        lines.append("            }}")
        lines.append("          />")

        lines.append("")

        lines.append("          <div")
        lines.append("            style={{")
        lines.append('              position: "absolute",')
        lines.append("              bottom: 80,")
        lines.append("              left: 0,")
        lines.append("              right: 0,")
        lines.append('              textAlign: "center",')
        lines.append("              fontSize: 58,")
        lines.append('              fontWeight: "bold",')
        lines.append('              color: "white",')
        lines.append('              textShadow: "0 0 20px black",')
        lines.append("            }}")
        lines.append("          >")
        lines.append(f"            {scene.caption}")
        lines.append("          </div>")

        lines.append("        </AbsoluteFill>")
        lines.append("      </Sequence>")

        current_frame += frames

    lines.append("    </AbsoluteFill>")
    lines.append("  );")
    lines.append("}")

    state.remotion_script = "\n".join(lines)

    return state