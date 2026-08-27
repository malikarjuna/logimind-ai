from app.state import LogisticsState
from app.tools.exception_tool import get_exception


def exception_agent(
    state: LogisticsState,
) -> LogisticsState:

    print("\n===== EXCEPTION AGENT =====")

    # -------------------------
    # Get AWB
    # -------------------------
    awb = state.get("awb_number")

    # -------------------------
    # Validate AWB
    # -------------------------
    if not awb:

        state["exception_response"] = (
            "I need an AWB number to investigate the shipment delay."
        )

        return state

    # -------------------------
    # Call exception tool
    # -------------------------
    info = get_exception(awb)

    # -------------------------
    # No exception information
    # -------------------------
    if info is None:

        state["exception_response"] = (
            f"I could not find any exception information "
            f"for shipment {awb}."
        )

        return state

    # -------------------------
    # Store exception data
    # -------------------------
    state["exception_data"] = info

    # -------------------------
    # Build response
    # -------------------------
    state["exception_response"] = (
        f"The shipment is delayed because "
        f"{info['reason']} "
        f"The expected delay duration is "
        f"{info['delay']}."
    )

    return state