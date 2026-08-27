SHIPMENTS = {

    "AWB123": {

        "awb": "AWB123",

        "origin": "Delhi",

        "destination": "Hyderabad",

        "location": "Hyderabad",

        "status": "In Transit",

        "expected_delivery": "August 1, 2026",

        "last_updated": "July 30, 2026 09:30 AM",

    },

    "AWB456": {

        "awb": "AWB456",

        "origin": "Mumbai",

        "destination": "Hyderabad",

        "location": "Bangalore",

        "status": "Delayed",

        "expected_delivery": "August 2, 2026",

        "last_updated": "July 28, 2026 08:15 AM",

    }

}


def get_shipment(awb: str):

    return SHIPMENTS.get(awb)