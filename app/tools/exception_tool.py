EXCEPTIONS = {

    "AWB456": {

        "type": "Sorting Delay",

        "reason": "Shipment is held at Bangalore hub.",

        "delay": "18 hours",

        "recommendation": "Priority sorting",

    }

}


def get_exception(awb: str):

    return EXCEPTIONS.get(awb)