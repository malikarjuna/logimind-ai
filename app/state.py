from typing import Any, TypedDict


class LogisticsState(TypedDict, total=False):

    # User request
    user_input: str

    # Extracted AWB
    awb_number: str

    # Planner
    plan: list[str]

    # Context
    conversation_context: dict[str, Any]

    # Shipment Data
    shipment_data: dict[str, Any]

    exception_data: dict[str, Any]

    # Agent outputs
    tracking_response: str

    exception_response: str

    customer_response: str

    fallback_response: str

    # Legacy
    intent: str

    selected_agent: str

    agent_response: str

    # Final output
    final_response: str