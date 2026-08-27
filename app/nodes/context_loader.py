from app.state import LogisticsState
from app.memory.conversation_memory import MEMORY


def context_loader(
    state: LogisticsState,
) -> LogisticsState:

    state["conversation_context"] = {

        "history": MEMORY["conversation"][-5:],

        "previous_awb": MEMORY["last_awb"],

        "previous_plan": MEMORY["last_plan"],

    }

    return state