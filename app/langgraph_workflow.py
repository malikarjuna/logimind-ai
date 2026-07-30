from typing import Literal

from langgraph.graph import StateGraph, START, END

from app.state import LogisticsState

from app.nodes.preprocessor import preprocessor
from app.nodes.context_loader import context_loader

from app.supervisor import supervisor

from app.agents.shipment_agent import shipment_agent
from app.agents.exception_agent import exception_agent
from app.agents.customer_agent import customer_agent


# --------------------------------------------------
# ROUTING FUNCTION
# --------------------------------------------------

def route_to_agent(
    state: LogisticsState,
) -> Literal[
    "shipment_agent",
    "exception_agent",
    "customer_agent",
    "unknown",
]:

    selected_agent = state.get("selected_agent")

    if selected_agent == "shipment_agent":
        return "shipment_agent"

    elif selected_agent == "exception_agent":
        return "exception_agent"

    elif selected_agent == "customer_agent":
        return "customer_agent"

    return "unknown"


# --------------------------------------------------
# UNKNOWN NODE
# --------------------------------------------------

def unknown_agent(
    state: LogisticsState,
) -> LogisticsState:

    return {
        **state,
        "agent_response": (
            "I'm sorry, I can currently help with "
            "shipment tracking, shipment exceptions, "
            "and customer communication."
        ),
    }


# --------------------------------------------------
# BUILD GRAPH
# --------------------------------------------------

def build_logistics_graph():

    workflow = StateGraph(LogisticsState)

    # ----------------------------------------------
    # Add Nodes
    # ----------------------------------------------

    workflow.add_node(
        "preprocessor",
        preprocessor,
    )

    workflow.add_node(
        "context_loader",
        context_loader,
    )

    workflow.add_node(
        "supervisor",
        supervisor,
    )

    workflow.add_node(
        "shipment_agent",
        shipment_agent,
    )

    workflow.add_node(
        "exception_agent",
        exception_agent,
    )

    workflow.add_node(
        "customer_agent",
        customer_agent,
    )

    workflow.add_node(
        "unknown",
        unknown_agent,
    )

    # ----------------------------------------------
    # Start
    # ----------------------------------------------

    workflow.add_edge(
        START,
        "preprocessor",
    )

    workflow.add_edge(
        "preprocessor",
        "context_loader",
    )

    workflow.add_edge(
        "context_loader",
        "supervisor",
    )

    # ----------------------------------------------
    # Supervisor Routing
    # ----------------------------------------------

    workflow.add_conditional_edges(
        "supervisor",
        route_to_agent,
        {
            "shipment_agent": "shipment_agent",
            "exception_agent": "exception_agent",
            "customer_agent": "customer_agent",
            "unknown": "unknown",
        },
    )

    # ----------------------------------------------
    # End
    # ----------------------------------------------

    workflow.add_edge(
        "shipment_agent",
        END,
    )

    workflow.add_edge(
        "exception_agent",
        END,
    )

    workflow.add_edge(
        "customer_agent",
        END,
    )

    workflow.add_edge(
        "unknown",
        END,
    )

    return workflow.compile()