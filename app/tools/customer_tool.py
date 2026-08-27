from app.tools.shipment_tool import get_shipment
from app.tools.exception_tool import get_exception


def create_email(awb: str):

    shipment = get_shipment(awb)

    if shipment is None:
        return "Shipment not found."

    exception = get_exception(awb)

    # -------------------------
    # Shipment status
    # -------------------------
    status = shipment.get("status", "Unknown")

    if status.lower() == "delayed":
        status_message = "Your shipment is currently delayed."
    elif status.lower() == "delivered":
        status_message = "Your shipment has been delivered."
    elif status.lower() == "in transit":
        status_message = "Your shipment is currently in transit."
    else:
        status_message = f"Your shipment status is: {status}."

    # -------------------------
    # Exception information
    # -------------------------
    reason = "No issues reported."
    delay = "No delay"

    if exception:
        reason = exception.get("reason", reason)
        delay = exception.get("delay", delay)

    # -------------------------
    # Build customer message
    # -------------------------
    return f"""
Subject: Shipment Update ({awb})

Dear Customer,

{status_message}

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