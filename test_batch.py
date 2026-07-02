from time import perf_counter

from graph.state import PipelineState

from agents.intent_parser import run as intent
from agents.image_analyzer import run as analyzer
from agents.storyboard_writer import run as storyboard
from agents.script_generator import run as script
from agents.compiler import run as compiler
from agents.renderer import run as renderer


def step(name, func, state):
    print(f"\n========== {name} ==========")
    start = perf_counter()
    state = func(state)
    end = perf_counter()
    print(f"{name} completed in {end - start:.2f}s")
    return state


def main():

    state = PipelineState(
        user_prompt="Create a cinematic wedding reel with emotional captions and smooth transitions",
        image_folder="sample_images",
    )

    start = perf_counter()

    state = step("Intent Parser", intent, state)
    state = step("Image Analyzer", analyzer, state)
    state = step("Storyboard Writer", storyboard, state)
    state = step("Script Generator", script, state)
    state = step("Compiler", compiler, state)

    if state.compile_result.success:
        state = step("Renderer", renderer, state)
    else:
        print("\nCompiler failed. Renderer skipped.")

    end = perf_counter()

    print("\n========================================")
    print("PIPELINE SUMMARY")
    print("========================================")
    print("Success :", state.compile_result.success)
    print("Video   :", state.output_video)
    print("Error   :", state.compile_result.error)
    print(f"Total Time : {end - start:.2f} seconds")

    print("\nSelected Images")
    print("----------------------------------------")
    for image in state.selected_images:
        print(image)

    print("\nStoryboard")
    print("----------------------------------------")
    for scene in state.storyboard:
        print(scene)

    print("========================================")


if __name__ == "__main__":
    main()