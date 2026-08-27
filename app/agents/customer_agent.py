from app.state import LogisticsState
from app.tools.customer_tool import create_email


def customer_agent(
    state: LogisticsState,
) -> LogisticsState:

    print("\n===== CUSTOMER AGENT =====")

    awb = state.get("awb_number")

    if not awb:

        state["customer_response"] = (
            "No shipment number provided."
        )

        return state

    # -------------------------------------------------
    # Use existing shipment and exception data
    # when already available in workflow state.
    # -------------------------------------------------

    shipment = state.get("shipment_data")
    exception = state.get("exception_data")

    # -------------------------------------------------
    # If shipment data is not available,
    # allow customer tool to retrieve it.
    # -------------------------------------------------

    if shipment is None:

        state["customer_response"] = create_email(awb)

        return state

    # -------------------------------------------------
    # Build customer communication from existing state
    # -------------------------------------------------

    reason = "No issues reported."
    delay = "No delay"

    if exception:

        reason = exception.get(
            "reason",
            reason,
        )

        delay = exception.get(
            "delay",
            delay,
        )

    state["customer_response"] = f"""
Subject: Shipment Update ({awb})

Dear Customer,

Your shipment is currently {shipment["status"].lower()}.

Current Location:
{shipment["location"]}

Destination:
{shipment["destination"]}

Expected Delivery:
{shipment["expected_delivery"]}

Delay:
{delay}

Reason:
{reason}

Thank you.

Customer Support
"""

    return state