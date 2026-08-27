from app.state import LogisticsState
from app.tools.shipment_tool import get_shipment


def shipment_agent(
    state: LogisticsState,
) -> LogisticsState:

    print("\n===== SHIPMENT AGENT =====")

    awb = state.get("awb_number")

    shipment = get_shipment(awb)

    if shipment is None:

        state["tracking_response"] = (
            f"I could not find shipment {awb}."
        )

        return state

    state["shipment_data"] = shipment

    state["tracking_response"] = (
        f"{awb} is currently in **{shipment['location']}**."
    )

    return state