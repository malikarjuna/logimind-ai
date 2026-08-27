from app.state import LogisticsState
from app.memory.conversation_memory import MEMORY


def conversation_context(
    state: LogisticsState,
) -> LogisticsState:

    history = MEMORY.get(
        "conversation",
        []
    )

    previous_awb = MEMORY.get(
        "last_awb"
    )

    previous_plan = MEMORY.get(
        "last_plan"
    )

    state["conversation_context"] = {
        "history": history[-5:],      # Last 5 turns
        "previous_awb": previous_awb,
        "previous_plan": previous_plan,
    }

    return state