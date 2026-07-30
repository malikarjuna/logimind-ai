import re


def extract_awb_number(user_input: str) -> str | None:
    """
    Extract an AWB number from the user's input.

    Examples:

    "Where is AWB123?"
        -> "AWB123"

    "Track awb456"
        -> "AWB456"

    "Why is AWB999 delayed?"
        -> "AWB999"

    If no AWB number is found:
        -> None
    """

    if not user_input:
        return None

    match = re.search(
        r"\bAWB\d+\b",
        user_input.upper(),
    )

    if match:
        return match.group(0)

    return None