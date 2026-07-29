from app.agents.customer_agent import customer_agent


def test_customer(user_question):

    state = {
        "user_input": user_question
    }

    result = customer_agent(state)

    print("\n" + "=" * 60)
    print("USER QUESTION")
    print("=" * 60)
    print(user_question)

    print("\n" + "=" * 60)
    print("AGENT RESPONSE")
    print("=" * 60)
    print(result["agent_response"])


if __name__ == "__main__":

    test_customer(
        "Send a message to the customer about AWB456 delay."
    )

    test_customer(
        "Send a message to the customer about AWB123."
    )

    test_customer(
        "Send a message to the customer about AWB999."
    )

    test_customer(
        "Send a message to the customer about the delay."
    )