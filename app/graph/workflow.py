from app.nodes.access_control import access_control
from app.nodes.relevance_check import relevance_check
from app.nodes.no_answer import no_answer
from app.nodes.citations import build_citations
from app.nodes.memory import memory_node

from langgraph.graph import (
    StateGraph,
    START,
    END
)

def route_relevance(state):

    if state["is_relevant"]:
        return "generate_answer"

    return "no_answer"

from app.graph.state import GraphState
from app.nodes.retrieve import retrieve
from app.nodes.generate_answer import generate_answer

builder = StateGraph(GraphState)
builder.add_node("access_control",access_control)
builder.add_node("retrieve", retrieve)
builder.add_node("generate_answer", generate_answer)
builder.add_node("relevance_check",relevance_check)
builder.add_node("no_answer",no_answer)
builder.add_node("build_citations", build_citations)
builder.add_node("memory", memory_node)


builder.add_edge(START, "memory")
builder.add_edge("memory", "access_control")
builder.add_edge("access_control", "retrieve")
builder.add_edge("retrieve", "relevance_check")
builder.add_conditional_edges(
    "relevance_check",
    route_relevance,
    {
        "generate_answer": "generate_answer",
        "no_answer": "no_answer"
    }
)
builder.add_edge("generate_answer", "build_citations")
builder.add_edge("build_citations", END)
builder.add_edge("no_answer", END)

graph = builder.compile()