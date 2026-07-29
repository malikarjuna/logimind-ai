import re

from app.state import LogisticsState
from app.tools.exception_tool import investigate_exception


def extract_awb_number(user_input: str):

    match = re.search(r"\bAWB\d+\b", user_input.upper())

    if match:
        return match.group(0)

    return None


def exception_agent(state: LogisticsState) -> LogisticsState:

    user_input = state["user_input"]

    # Step 1: Extract AWB number
    awb_number = extract_awb_number(user_input)

    # Step 2: Check if AWB number exists
    if not awb_number:
        response = (
            "I could not find an AWB number in your request. "
            "Please provide your AWB number, for example AWB456."
        )

        return {
            **state,
            "agent_response": response,
        }

    # Step 3: Call Exception Tool
    result = investigate_exception(awb_number)

    # Step 4: Handle no exception information
    if not result["found"]:

        response = (
            f"I could not find any exception information "
            f"for shipment {awb_number}."
        )

        return {
            **state,
            "agent_response": response,
        }

    # Step 5: Get exception details
    exception = result["exception"]

    # Step 6: Create final response
    response = (
        f"Shipment {awb_number} is currently delayed.\n"
        f"Exception Type: {exception['exception_type']}\n"
        f"Reason: {exception['reason']}\n"
        f"Delay Duration: {exception['delay_duration']}\n"
        f"Recommended Action: {exception['recommended_action']}"
    )

    return {
        **state,
        "agent_response": response,
    }