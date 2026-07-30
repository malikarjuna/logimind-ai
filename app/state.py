from typing import Any, TypedDict


class LogisticsState(TypedDict, total=False):
    """
    Shared state flowing through LogiMind AI.
    """

    # User request
    user_input: str

    # Extracted AWB
    awb_number: str

    # Planner output
    plan: list[str]

    # Supervisor output (temporary; we'll remove later)
    intent: str
    selected_agent: str

    # Loaded data
    shipment_data: dict[str, Any]
    exception_data: dict[str, Any]

    # NEW: intermediate agent outputs
    tracking_response: str
    exception_response: str
    customer_response: str

    # Individual agent responses
tracking_response: str
exception_response: str
customer_response: str
fallback_response: str

# Legacy field
agent_response: str

# Final response returned by the workflow
final_response: str