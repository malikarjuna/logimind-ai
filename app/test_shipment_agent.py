from app.agents.shipment_agent import shipment_agent


def test(awb):

    state = {
        "awb_number": awb
    }

    result = shipment_agent(state)

    print("\n" + "=" * 60)
    print("AWB")
    print("=" * 60)

    print(awb)

    print("\nTRACKING RESPONSE")
    print("=" * 60)

    print(result["tracking_response"])


if __name__ == "__main__":

    test("AWB123")

    test("AWB456")

    test("AWB999")