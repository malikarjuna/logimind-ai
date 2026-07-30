from app.state import LogisticsState

from app.tools.tracking_tool import track_shipment
from app.tools.exception_tool import investigate_exception


def context_loader(
    state: LogisticsState,
) -> LogisticsState:
    """
    Loads all available business context into the shared state.

    If an AWB number exists:
    - Load shipment information
    - Load exception information

    Downstream agents simply consume this data instead of
    calling tools again.
    """

    awb_number = state.get("awb_number")

    if not awb_number:
        return state

    shipment_result = track_shipment(awb_number)

    exception_result = investigate_exception(awb_number)

    shipment_data = None
    if shipment_result["found"]:
        shipment_data = shipment_result["shipment"]

    exception_data = None
    if exception_result["found"]:
        exception_data = exception_result["exception"]

    return {
        **state,
        "shipment_data": shipment_data,
        "exception_data": exception_data,
    }