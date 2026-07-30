from app.langgraph_workflow import build_logistics_graph

from app.state import LogisticsState


graph = build_logistics_graph()


def run_test(user_input: str):

    initial_state: LogisticsState = {
        "user_input": user_input
    }

    final_state = graph.invoke(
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
        f"Plan           : "
        f"{final_state.get('plan')}"
    )

    print()

    print(
        "Tracking Response"
    )

    print("-" * 30)

    print(
        final_state.get(
            "tracking_response"
        )
    )

    print()

    print(
        "Exception Response"
    )

    print("-" * 30)

    print(
        final_state.get(
            "exception_response"
        )
    )

    print()

    print(
        "Customer Response"
    )

    print("-" * 30)

    print(
        final_state.get(
            "customer_response"
        )
    )

    print()

    print("=" * 60)
    print("FINAL RESPONSE")
    print("=" * 60)

    print(
        final_state.get(
            "final_response"
        )
    )


if __name__ == "__main__":

    questions = [

        "Where is AWB123?",

        "Why is AWB456 delayed?",

        "Send a message to the customer about AWB456.",

        "Track AWB456, investigate delay and notify customer.",

        "What is the weather today?",

    ]

    for q in questions:

        run_test(q)