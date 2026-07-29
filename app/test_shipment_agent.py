from app.agents.shipment_agent import shipment_agent


def test(question):

    state = {
        "user_input": question
    }

    result = shipment_agent(state)

    print("\n" + "=" * 60)
    print("USER QUESTION")
    print("=" * 60)

    print(question)

    print("\nAGENT RESPONSE")
    print("=" * 60)

    print(result["agent_response"])


if __name__ == "__main__":

    test("Where is AWB123?")

    test("Where is AWB456?")

    test("Where is AWB999?")

    test("Where is my parcel?")