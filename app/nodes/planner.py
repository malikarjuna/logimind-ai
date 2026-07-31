from app.state import LogisticsState


def planner_node(
    state: LogisticsState,
) -> LogisticsState:

    user_input = state["user_input"].lower()

    plan = []

    if "track" in user_input or "where" in user_input:

        plan.append("track_shipment")

    if "delay" in user_input:

        plan.append("investigate_exception")

    if (
        "customer" in user_input
        or "message" in user_input
        or "notify" in user_input
    ):

        plan.append("notify_customer")

    if not plan:

        plan.append("general_request")

    return {
        **state,
        "plan": plan,
    }