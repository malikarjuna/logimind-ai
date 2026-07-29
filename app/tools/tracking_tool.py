from app.data.shipment_data import SHIPMENTS


def track_shipment(awb_number: str):

    awb_number = awb_number.upper().strip()

    shipment = SHIPMENTS.get(awb_number)

    if shipment is None:
        return {
            "found": False,
            "awb_number": awb_number,
            "message": f"No shipment found for {awb_number}.",
        }

    return {
        "found": True,
        "awb_number": awb_number,
        "shipment": shipment,
    }