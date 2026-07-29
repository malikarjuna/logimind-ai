from app.agents.exception_agent import exception_agent


def test_exception(user_question):

    state = {
        "user_input": user_question
    }

    result = exception_agent(state)

    print("\n" + "=" * 60)
    print("USER QUESTION")
    print("=" * 60)
    print(user_question)

    print("\n" + "=" * 60)
    print("AGENT RESPONSE")
    print("=" * 60)
    print(result["agent_response"])


if __name__ == "__main__":

    test_exception("Why is AWB456 delayed?")

    test_exception("Why is AWB123 delayed?")

    test_exception("Why is AWB999 delayed?")

    test_exception("Why is my shipment delayed?")