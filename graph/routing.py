from graph.state import PipelineState


def should_retry(state: PipelineState) -> str:
    """
    Decide whether the pipeline should retry script generation
    or proceed to rendering.
    """

    if state.compile_result.success:
        return "render"

    if state.retry_count < state.max_retries:
        return "fix"

    return "failed"