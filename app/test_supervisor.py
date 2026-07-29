from app.supervisor import supervisor


def test_question(question):

    print("\n" + "=" * 50)
    print("USER QUESTION")
    print("=" * 50)

    print(question)

    state = {
        "user_input": question
    }

    result = supervisor(state)

    print("\nSUPERVISOR DECISION")
    print("=" * 50)

    print("Intent         :", result.get("intent"))
    print("Selected Agent :", result.get("selected_agent"))


if __name__ == "__main__":

    questions = [
        "Where is AWB123?",
        "Has my parcel reached Hyderabad?",
        "Why is AWB123 delayed?",
        "Why is my shipment stuck in Bangalore?",
        "Send a message to the customer about the delay",
        "Send an SMS to the customer",
        "What is the weather today?",
    ]

    for question in questions:
        test_question(question)