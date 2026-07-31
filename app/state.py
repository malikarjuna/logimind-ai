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

    # Supervisor output
    intent: str
    selected_agent: str

    # Loaded shipment context
    shipment_data: dict[str, Any]
    exception_data: dict[str, Any]

    # Agent outputs
    tracking_response: str
    exception_response: str
    customer_response: str
    fallback_response: str

    # Legacy response (temporary)
    agent_response: str

    # Final response
    final_response: str