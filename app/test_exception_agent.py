from app.nodes.preprocessor import preprocessor
from app.nodes.context_loader import context_loader
from app.agents.exception_agent import exception_agent


questions = [
    "Why is AWB456 delayed?",
    "Why is AWB123 delayed?",
    "Why is AWB999 delayed?",
    "Why is my shipment delayed?",
]


for question in questions:

    print("\n" + "=" * 60)
    print("USER QUESTION")
    print("=" * 60)
    print(question)

    state = {
        "user_input": question
    }

    # Step 1: Extract AWB
    state = preprocessor(state)

    # Step 2: Load context
    state = context_loader(state)

    # Step 3: Run Exception Agent
    state = exception_agent(state)

    print("\n" + "=" * 60)
    print("AWB")
    print("=" * 60)
    print(state.get("awb_number"))

    print("\n" + "=" * 60)
    print("EXCEPTION RESPONSE")
    print("=" * 60)
    print(
        state.get(
            "exception_response",
            "No exception response generated."
        )
    )