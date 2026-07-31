from app.state import LogisticsState


def response_builder(
    state: LogisticsState,
) -> LogisticsState:

    print(">>> RESPONSE BUILDER EXECUTED <<<")

    # -------------------------
    # Fallback
    # -------------------------
    if state.get("fallback_response"):

        state["final_response"] = state["fallback_response"]
        return state

    # -------------------------
    # Customer email
    # -------------------------
    if state.get("customer_response"):

        state["final_response"] = state["customer_response"]
        return state

    # -------------------------
    # Tracking + Exception
    # -------------------------
    if (
        state.get("tracking_response")
        and state.get("exception_response")
    ):

        state["final_response"] = (
            state["tracking_response"]
            + "\n\n"
            + state["exception_response"]
        )

        return state

    # -------------------------
    # Tracking only
    # -------------------------
    if state.get("tracking_response"):

        state["final_response"] = (
            state["tracking_response"]
        )

        return state

    # -------------------------
    # Exception only
    # -------------------------
    if state.get("exception_response"):

        state["final_response"] = (
            state["exception_response"]
        )

        return state

    # -------------------------
    # Nothing found
    # -------------------------
    state["final_response"] = (
        "No response could be generated."
    )

    return state