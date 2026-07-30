from langchain_core.prompts import ChatPromptTemplate

from app.state import LogisticsState
from app.llm import llm


# --------------------------------------------------
# Prompt
# --------------------------------------------------

exception_prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """
You are a logistics exception investigation assistant.

Answer ONLY using the exception information provided.

Do not invent reasons, delays, actions, or shipment events.

If exception information is unavailable,
clearly say so.

Keep the answer professional and concise.
""",
        ),
        (
            "human",
            """
User Question:
{user_input}

Exception Information:
{exception_data}
""",
        ),
    ]
)


# --------------------------------------------------
# Exception Agent
# --------------------------------------------------

def exception_agent(
    state: LogisticsState,
) -> LogisticsState:

    user_input = state["user_input"]

    exception_data = state.get(
        "exception_data"
    )

    awb_number = state.get(
        "awb_number"
    )

    # -----------------------------
    # No AWB
    # -----------------------------

    if not awb_number:

        return {
            **state,
            "agent_response":
                "Please provide the shipment AWB number "
                "so I can investigate the delay.",
        }

    # -----------------------------
    # No exception found
    # -----------------------------

    if not exception_data:

        return {
            **state,
            "agent_response":
                f"I could not find any exception information "
                f"for shipment {awb_number}.",
        }

    # -----------------------------
    # Ask LLM
    # -----------------------------

    prompt = exception_prompt.invoke(
        {
            "user_input": user_input,
            "exception_data": exception_data,
        }
    )

    response = llm.invoke(
        prompt
    )

    return {
        **state,
        "agent_response": response.content,
    }