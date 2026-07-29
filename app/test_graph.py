from app.graph import graph


def run_test(question):

    print("\n" + "=" * 60)
    print("USER")
    print("=" * 60)

    print(question)

    initial_state = {
        "user_input": question
    }

    final_state = graph.invoke(initial_state)

    print("\nFINAL STATE")
    print("=" * 60)

    print("Intent         :", final_state.get("intent"))
    print("Selected Agent :", final_state.get("selected_agent"))
    print("Agent Response :", final_state.get("agent_response"))


if __name__ == "__main__":

    run_test(
        "Where is AWB123?"
    )

    run_test(
        "Why is AWB123 delayed?"
    )

    run_test(
        "Send a message to the customer about the delay"
    )

    run_test(
        "What is the weather today?"
    )