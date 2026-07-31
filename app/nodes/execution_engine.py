from app.state import LogisticsState

from app.agents.shipment_agent import shipment_agent
from app.agents.exception_agent import exception_agent
from app.agents.customer_agent import customer_agent
from app.agents.fallback_agent import fallback_agent


def execution_engine(
    state: LogisticsState,
) -> LogisticsState:

    plan = state.get("plan", [])

    current_state = state.copy()

    for task in plan:

        # -----------------------------------------
        # Shipment Tracking
        # -----------------------------------------
        if task == "track_shipment":

            result = shipment_agent(current_state)

            current_state["tracking_response"] = result.get(
                "agent_response"
            )

        # -----------------------------------------
        # Shipment Exception
        # -----------------------------------------
        elif task == "investigate_exception":

            result = exception_agent(current_state)

            current_state["exception_response"] = result.get(
                "agent_response"
            )

        # -----------------------------------------
        # Customer Communication
        # -----------------------------------------
        elif task == "notify_customer":

            result = customer_agent(current_state)

            current_state["customer_response"] = result.get(
                "agent_response"
            )

        # -----------------------------------------
        # Fallback Agent
        # -----------------------------------------
        elif task == "general_request":

            result = fallback_agent(current_state)

            current_state["fallback_response"] = result.get(
                "fallback_response"
            )

    return current_state