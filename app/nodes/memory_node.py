from app.state import LogisticsState
from app.memory.conversation_memory import MEMORY


def memory_node(
    state: LogisticsState,
) -> LogisticsState:

    # Restore previous AWB if user didn't provide one
    if (
        not state.get("awb_number")
        and MEMORY["last_awb"]
    ):
        state["awb_number"] = MEMORY["last_awb"]

    return state