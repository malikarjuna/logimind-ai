from langgraph.graph import StateGraph, END

from app.state import LogisticsState

from app.nodes.preprocessor import preprocessor
from app.nodes.memory_node import memory_node
from app.nodes.context_loader import context_loader
from app.nodes.planner import planner_node
from app.nodes.execution_engine import execution_engine
from app.nodes.response_builder import response_builder


def build_logistics_graph():

    workflow = StateGraph(LogisticsState)

    workflow.add_node(
        "preprocessor",
        preprocessor,
    )

    workflow.add_node(
        "memory",
        memory_node,
    )

    workflow.add_node(
        "context_loader",
        context_loader,
    )

    workflow.add_node(
        "planner",
        planner_node,
    )

    workflow.add_node(
        "execution_engine",
        execution_engine,
    )

    workflow.add_node(
        "response_builder",
        response_builder,
    )

    workflow.set_entry_point(
        "preprocessor"
    )

    workflow.add_edge(
        "preprocessor",
        "memory",
    )

    workflow.add_edge(
        "memory",
        "context_loader",
    )

    workflow.add_edge(
        "context_loader",
        "planner",
    )

    workflow.add_edge(
        "planner",
        "execution_engine",
    )

    workflow.add_edge(
        "execution_engine",
        "response_builder",
    )

    workflow.add_edge(
        "response_builder",
        END,
    )

    return workflow.compile()