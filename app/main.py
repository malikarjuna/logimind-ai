from app.langgraph_workflow import (
    build_logistics_graph
)

from app.state import LogisticsState


# ==================================================
# BUILD GRAPH ONCE
# ==================================================

logistics_graph = build_logistics_graph()


# ==================================================
# RUN LOGISTICS AGENT
# ==================================================

def run_logistics_agent(
    user_input: str,
    conversation_history: list[str],
    pending_request: str = "",
    awb_number: str = "",
):

    # ----------------------------------------------
    # Create initial state
    # ----------------------------------------------

    initial_state: LogisticsState = {
        "user_input": user_input,
        "conversation_history": conversation_history,
        "pending_request": pending_request,
        "awb_number": awb_number,
    }


    # ----------------------------------------------
    # Run LangGraph
    # ----------------------------------------------

    final_state = logistics_graph.invoke(
        initial_state
    )


    # ----------------------------------------------
    # Display result
    # ----------------------------------------------

    print("\n" + "=" * 60)
    print("LOGISTICS AI RESULT")
    print("=" * 60)

    print(
        f"User Input     : "
        f"{final_state.get('user_input')}"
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


    # ----------------------------------------------
    # Update conversation history
    # ----------------------------------------------

    updated_history = conversation_history.copy()

    updated_history.append(
        f"User: {user_input}"
    )

    updated_history.append(
        "Assistant: "
        f"{final_state.get('agent_response', '')}"
    )


    # ----------------------------------------------
    # Return updated memory
    # ----------------------------------------------

    return (
        final_state,
        updated_history,
        final_state.get(
            "pending_request",
            ""
        ),
        final_state.get(
            "awb_number",
            awb_number
        ),
    )


# ==================================================
# MAIN PROGRAM
# ==================================================

if __name__ == "__main__":

    print(
        "LogiMind AI started!"
    )

    print(
        "Type 'exit' or 'quit' to stop."
    )


    # ----------------------------------------------
    # Conversation memory
    # ----------------------------------------------

    conversation_history = []

    pending_request = ""

    awb_number = ""


    # ----------------------------------------------
    # Conversation loop
    # ----------------------------------------------

    while True:

        user_input = input(
            "\nYou: "
        )


        # ------------------------------------------
        # Exit
        # ------------------------------------------

        if user_input.lower().strip() in [
            "exit",
            "quit",
        ]:

            print(
                "Exiting Logistics AI..."
            )

            break


        # ------------------------------------------
        # Empty input
        # ------------------------------------------

        if not user_input.strip():

            print(
                "Please enter a question."
            )

            continue


        # ------------------------------------------
        # Run AI
        # ------------------------------------------

        (
            final_state,
            conversation_history,
            pending_request,
            awb_number,
        ) = run_logistics_agent(
            user_input,
            conversation_history,
            pending_request,
            awb_number,
        )