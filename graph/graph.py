from langgraph.graph import StateGraph, END

from graph.state import PipelineState
from graph.routing import should_retry

from agents.intent_parser import run as intent_parser
from agents.image_analyzer import run as image_analyzer
from agents.storyboard_writer import run as storyboard_writer
from agents.script_generator import run as script_generator
from agents.compiler import run as compiler
from agents.fixer import run as fixer
from agents.renderer import run as renderer


builder = StateGraph(PipelineState)

builder.add_node("intent_parser", intent_parser)
builder.add_node("image_analyzer", image_analyzer)
builder.add_node("storyboard_writer", storyboard_writer)
builder.add_node("script_generator", script_generator)
builder.add_node("compiler", compiler)
builder.add_node("fixer", fixer)
builder.add_node("renderer", renderer)

builder.set_entry_point("intent_parser")

builder.add_edge("intent_parser", "image_analyzer")
builder.add_edge("image_analyzer", "storyboard_writer")
builder.add_edge("storyboard_writer", "script_generator")
builder.add_edge("script_generator", "compiler")

builder.add_conditional_edges(
    "compiler",
    should_retry,
    {
        "fix": "fixer",
        "render": "renderer",
        "failed": END,
    },
)

builder.add_edge("fixer", "compiler")
builder.add_edge("renderer", END)

graph = builder.compile()