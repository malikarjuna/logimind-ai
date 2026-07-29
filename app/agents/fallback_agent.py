from app.state import LogisticsState


def fallback_agent(state: LogisticsState) -> LogisticsState:

    response = (
        "I'm sorry, I can currently help with "
        "shipment tracking, shipment exceptions, "
        "and customer communication."
    )

    return {
        **state,
        "agent_response": response,
    }