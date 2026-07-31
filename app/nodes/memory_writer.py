from app.state import LogisticsState
from app.memory.conversation_memory import MEMORY


def memory_writer(
    state: LogisticsState,
) -> LogisticsState:
    """
    Save the latest AWB into conversation memory.
    """

    awb = state.get("awb_number")

    if awb:
        MEMORY["last_awb"] = awb

    return state