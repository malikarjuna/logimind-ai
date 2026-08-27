from app.state import LogisticsState


def response_builder(
    state: LogisticsState,
) -> LogisticsState:

    print(">>> RESPONSE BUILDER EXECUTED <<<")

    parts = []

    # -----------------------------------------
    # Shipment Status
    # -----------------------------------------
    if state.get("tracking_response"):

        parts.append(

            "Shipment Status\n"
            "----------------\n"
            + state["tracking_response"]

        )

    # -----------------------------------------
    # Delay Investigation
    # -----------------------------------------
    if state.get("exception_response"):

        parts.append(

            "Delay Investigation\n"
            "-------------------\n"
            + state["exception_response"]

        )

    # -----------------------------------------
    # Customer Communication
    # -----------------------------------------
    if state.get("customer_response"):

        parts.append(

            "Customer Communication\n"
            "----------------------\n"
            + state["customer_response"]

        )

    # -----------------------------------------
    # General / Fallback Response
    # -----------------------------------------
    if state.get("fallback_response"):

        parts.append(

            state["fallback_response"]

        )

    # -----------------------------------------
    # Nothing to return
    # -----------------------------------------
    if not parts:

        parts.append(

            "No response could be generated."

        )

    state["final_response"] = "\n\n".join(parts)

    return state