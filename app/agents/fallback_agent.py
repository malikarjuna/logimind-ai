from app.state import LogisticsState


def fallback_agent(
    state: LogisticsState,
) -> LogisticsState:
    """
    Handles requests outside the supported logistics domain.
    """

    state["fallback_response"] = (
        "I'm LogiMind AI, your Logistics Assistant.\n\n"
        "I can help you with:\n"
        "• Shipment Tracking\n"
        "• Shipment Delay Investigation\n"
        "• Customer Notifications\n\n"
        "I cannot answer general questions such as:\n"
        "• Weather\n"
        "• Sports\n"
        "• Current News\n"
        "• General Knowledge"
    )

    return state