from app.state import LogisticsState
from app.tools.awb_tool import extract_awb_number


def preprocessor(  # <-- IMPORTANT: function name is preprocessor
    state: LogisticsState,
) -> LogisticsState:
    """
    Extract common information from the user's request
    before routing to specialist agents.
    """

    user_input = state.get("user_input", "")

    awb_number = extract_awb_number(user_input)

    return {
        **state,
        "awb_number": awb_number,
    }