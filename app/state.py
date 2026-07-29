from typing import TypedDict, List


class LogisticsState(TypedDict, total=False):

    # Current user message
    user_input: str

    # Supervisor decision
    intent: str
    selected_agent: str

    # Agent response
    agent_response: str

    # Final response
    final_response: str

    # Conversation history
    conversation_history: List[str]

    # Store a request that needs more information
    pending_request: str

    # Store AWB number across conversation
    awb_number: str