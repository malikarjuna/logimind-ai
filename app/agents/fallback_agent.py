from app.state import LogisticsState


def fallback_agent(
    state: LogisticsState,
) -> LogisticsState:

    print("\n===== FALLBACK AGENT =====")

    state["fallback_response"] = (

        "I'm LogiMind AI, your Logistics Assistant.\n\n"

        "I can help you with:\n"

        "• Shipment Tracking\n"

        "• Shipment Delay Investigation\n"

        "• Customer Notifications\n\n"

        "I cannot answer:\n"

        "• Weather\n"

        "• Sports\n"

        "• News\n"

        "• General Knowledge"

    )

    return state