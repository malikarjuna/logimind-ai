from langgraph.graph import StateGraph, START, END

from app.state import LogisticsState

from app.supervisor import supervisor

from app.agents.shipment_agent import shipment_agent
from app.agents.exception_agent import exception_agent
from app.agents.customer_agent import customer_agent
from app.agents.fallback_agent import fallback_agent


# -----------------------------------
# CREATE GRAPH
# -----------------------------------

builder = StateGraph(LogisticsState)


# -----------------------------------
# ADD NODES
# -----------------------------------

builder.add_node("supervisor", supervisor)

builder.add_node("shipment_agent", shipment_agent)

builder.add_node("exception_agent", exception_agent)

builder.add_node("customer_agent", customer_agent)

builder.add_node("fallback_agent", fallback_agent)

# -----------------------------------
# START → SUPERVISOR
# -----------------------------------

builder.add_edge(START, "supervisor")


# -----------------------------------
# ROUTING FUNCTION
# -----------------------------------

def route_from_supervisor(state: LogisticsState) -> str:

    selected_agent = state.get(
        "selected_agent",
        "none"
    )

    return selected_agent


# -----------------------------------
# CONDITIONAL ROUTING
# -----------------------------------

builder.add_conditional_edges(
    "supervisor",
    route_from_supervisor,
    {
        "shipment_agent": "shipment_agent",
        "exception_agent": "exception_agent",
        "customer_agent": "customer_agent",
        "none": "fallback_agent",
    },
)


# -----------------------------------
# AGENTS → END
# -----------------------------------

builder.add_edge(
    "shipment_agent",
    END
)

builder.add_edge(
    "exception_agent",
    END
)

builder.add_edge(
    "fallback_agent",
    END
)

builder.add_edge(
    "customer_agent",
    END
)


# -----------------------------------
# COMPILE GRAPH
# -----------------------------------

graph = builder.compile()

