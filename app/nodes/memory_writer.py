from app.state import LogisticsState
from app.memory.conversation_memory import MEMORY


def memory_writer(
    state: LogisticsState,
) -> LogisticsState:

    print(">>> MEMORY WRITER EXECUTED <<<")

    print("Before:", MEMORY)

    if state.get("awb_number"):
        MEMORY["last_awb"] = state["awb_number"]

    if state.get("intent"):
        MEMORY["last_intent"] = state["intent"]

    if state.get("plan"):
        MEMORY["last_plan"] = state["plan"]

    MEMORY["conversation"].append(
        {
            "user": state.get("user_input"),
            "assistant": state.get("final_response"),
        }
    )

    print("After:", MEMORY)

    return state