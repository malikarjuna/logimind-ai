from langchain_core.prompts import ChatPromptTemplate

from app.state import LogisticsState
from app.llm import llm


# --------------------------------------------------
# Prompt
# --------------------------------------------------

shipment_prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """
You are a logistics shipment tracking assistant.

Answer ONLY using the shipment information
provided in the context.

Do not invent:

- shipment status
- locations
- delivery dates
- tracking events

If information is unavailable,
clearly say so.

Keep your response concise,
professional and helpful.
""",
        ),
        (
            "human",
            """
User Question:
{user_input}

Shipment Information:
{shipment_data}
""",
        ),
    ]
)


# --------------------------------------------------
# Shipment Agent
# --------------------------------------------------

def shipment_agent(
    state: LogisticsState,
) -> LogisticsState:

    user_input = state["user_input"]

    shipment_data = state.get(
        "shipment_data"
    )

    if shipment_data is None:

        awb = state.get("awb_number")

        if awb:

            response = (
                f"I could not find any shipment "
                f"information for {awb}."
            )

        else:

            response = (
                "I could not find an AWB number "
                "in your request. Please provide "
                "your AWB number, for example AWB123."
            )

        return {
            **state,
            "agent_response": response,
        }

    prompt = shipment_prompt.invoke(
        {
            "user_input": user_input,
            "shipment_data": shipment_data,
        }
    )

    llm_response = llm.invoke(
        prompt
    )

    return {
        **state,
        "agent_response": llm_response.content,
    }