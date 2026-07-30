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

    # Simulate workflow
    state = preprocessor(state)
    state = context_loader(state)
    state = exception_agent(state)

    print("\n" + "=" * 60)
    print("AGENT RESPONSE")
    print("=" * 60)
    print(state["agent_response"])