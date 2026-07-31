from app.state import LogisticsState
from app.memory.conversation_memory import MEMORY


def update_memory(
    state: LogisticsState,
) -> LogisticsState:

    awb = state.get("awb_number")

    if awb:
        MEMORY["last_awb"] = awb

    MEMORY["history"].append(
        {
            "user": state.get("user_input"),
            "response": state.get("agent_response")
        }
    )

    return state