EXCEPTION_DATA = {
    "AWB456": {
        "exception_type": "Sorting Delay",
        "reason": "Shipment is held at the Bangalore hub due to a sorting delay.",
        "delay_duration": "18 hours",
        "recommended_action": "Priority sorting and shipment status update."
    }
}


def investigate_exception(awb_number: str):

    exception = EXCEPTION_DATA.get(awb_number)

    if not exception:
        return {
            "found": False,
            "awb_number": awb_number,
        }

    return {
        "found": True,
        "awb_number": awb_number,
        "exception": exception,
    }