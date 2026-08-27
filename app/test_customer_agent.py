from app.agents.customer_agent import customer_agent


def test_customer(user_question, awb_number):

    state = {
        "user_input": user_question,
        "awb_number": awb_number
    }

    result = customer_agent(state)

    print("\n" + "=" * 60)
    print("USER QUESTION")
    print("=" * 60)
    print(user_question)

    print("\n" + "=" * 60)
    print("AWB")
    print("=" * 60)
    print(result.get("awb_number"))

    print("\n" + "=" * 60)
    print("CUSTOMER RESPONSE")
    print("=" * 60)
    print(result.get("customer_response"))


if __name__ == "__main__":

    test_customer(
        "Send a message to the customer about AWB456 delay.",
        "AWB456"
    )

    test_customer(
        "Send a message to the customer about AWB123.",
        "AWB123"
    )

    test_customer(
        "Send a message to the customer about AWB999.",
        "AWB999"
    )

    test_customer(
        "Send a message to the customer about the delay.",
        None
    )