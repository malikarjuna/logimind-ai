from app.state import LogisticsState
from app.memory.conversation_memory import MEMORY


def save_memory(
    state: LogisticsState,
) -> LogisticsState:
    """
    Save useful conversation information.
    """

    awb = state.get("awb_number")

    if awb:
        MEMORY["last_awb"] = awb

    return state