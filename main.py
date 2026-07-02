from pathlib import Path
from time import perf_counter

from graph.state import PipelineState

from agents.intent_parser import run as intent
from agents.image_analyzer import run as analyzer
from agents.storyboard_writer import run as storyboard
from agents.script_generator import run as script
from agents.compiler import run as compiler
from agents.renderer import run as renderer


class VideoPipeline:

    def __init__(self):
        pass

    def run(
        self,
        prompt: str,
        image_folder: str,
    ) -> PipelineState:

        state = PipelineState(
            user_prompt=prompt,
            image_folder=image_folder,
        )

        start = perf_counter()

        print("\n==============================")
        print("IMAGE TO VIDEO PIPELINE")
        print("==============================")

        state = intent(state)
        print("✓ Intent Parser")

        state = analyzer(state)
        print("✓ Image Analyzer")

        state = storyboard(state)
        print("✓ Storyboard")

        state = script(state)
        print("✓ Script Generator")

        state = compiler(state)
        print("✓ Compiler")

        if state.compile_result.success:
            state = renderer(state)
            print("✓ Renderer")
        else:
            print("✗ Compiler failed")

        end = perf_counter()

        print("\n==============================")
        print("PIPELINE COMPLETE")
        print("==============================")

        print("Success :", state.compile_result.success)
        print("Video   :", state.output_video)
        print("Time    :", round(end - start, 2), "seconds")

        if state.compile_result.error:
            print("\nERROR")
            print(state.compile_result.error)

        return state


if __name__ == "__main__":

    pipeline = VideoPipeline()

    pipeline.run(
        prompt="Create a cinematic wedding reel with emotional captions and smooth transitions.",
        image_folder="sample_images",
    )