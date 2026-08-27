from app.state import LogisticsState
from app.registry import AGENT_REGISTRY


def execution_engine(
    state: LogisticsState,
) -> LogisticsState:

    plan = state.get("plan", [])

    current_state = state.copy()

    for task in plan:

        agent = AGENT_REGISTRY.get(task)

        if agent is None:

            print(f"\nUnknown task: {task}")

            continue

        current_state = agent(current_state)

    return current_state