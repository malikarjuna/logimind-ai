from typing import Literal

from langgraph.graph import StateGraph, START, END

from app.state import LogisticsState

from app.supervisor import supervisor

from app.agents.shipment_agent import shipment_agent
from app.agents.exception_agent import exception_agent
from app.agents.customer_agent import customer_agent


# ==================================================
# 1. ROUTING FUNCTION
# ==================================================

def route_to_agent(
    state: LogisticsState,
) -> Literal[
    "shipment_agent",
    "exception_agent",
    "customer_agent",
    "unknown",
]:

    selected_agent = state.get(
        "selected_agent"
    )

    if selected_agent == "shipment_agent":
        return "shipment_agent"

    if selected_agent == "exception_agent":
        return "exception_agent"

    if selected_agent == "customer_agent":
        return "customer_agent"

    return "unknown"


# ==================================================
# 2. UNKNOWN AGENT
# ==================================================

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


# ==================================================
# 3. BUILD GRAPH
# ==================================================

def build_logistics_graph():

    workflow = StateGraph(
        LogisticsState
    )


    # ----------------------------------------------
    # ADD NODES
    # ----------------------------------------------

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
    # START
    # ----------------------------------------------

    workflow.add_edge(
        START,
        "supervisor",
    )


    # ----------------------------------------------
    # SUPERVISOR → AGENT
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
    # AGENTS → END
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


    # ----------------------------------------------
    # COMPILE GRAPH
    # ----------------------------------------------

    return workflow.compile()