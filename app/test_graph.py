from app.langgraph_workflow import build_logistics_graph
from app.state import LogisticsState


# Build the LangGraph workflow
logistics_graph = build_logistics_graph()


def run_test(user_input: str):

    initial_state: LogisticsState = {
        "user_input": user_input
    }

    final_state = logistics_graph.invoke(
        initial_state
    )

    print("\n" + "=" * 60)
    print("USER")
    print("=" * 60)
    print(user_input)

    print("\n" + "=" * 60)
    print("FINAL STATE")
    print("=" * 60)

    print(
        f"AWB            : "
        f"{final_state.get('awb_number')}"
    )

    print(
        f"Intent         : "
        f"{final_state.get('intent')}"
    )

    print(
        f"Selected Agent : "
        f"{final_state.get('selected_agent')}"
    )

    print(
        f"Agent Response : "
        f"{final_state.get('agent_response')}"
    )


if __name__ == "__main__":

    test_questions = [

        "Where is AWB123?",

        "Why is AWB456 delayed?",

        "Send a message to the customer about AWB456.",

        "What is the weather today?",

    ]

    for question in test_questions:

        run_test(question)