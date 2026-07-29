import re

from langchain_core.prompts import ChatPromptTemplate

from app.state import LogisticsState
from app.tools.tracking_tool import track_shipment
from app.llm import llm


# --------------------------------------------------
# Extract AWB number
# --------------------------------------------------

def extract_awb_number(user_input: str):

    match = re.search(
        r"\bAWB\d+\b",
        user_input.upper()
    )

    if match:
        return match.group(0)

    return None


# --------------------------------------------------
# Prompt for response generation
# --------------------------------------------------

shipment_prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """
You are a logistics shipment tracking assistant.

Answer the user's question using ONLY the shipment
information provided in the context.

Do not invent:
- shipment locations
- delivery dates
- shipment statuses
- tracking events

If the information is not available, clearly say so.

Keep the answer concise and professional.
""",
        ),
        (
            "human",
            """
User question:
{user_input}

Shipment information:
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

    # Step 1: Extract AWB number
    awb_number = extract_awb_number(
        user_input
    )

    if not awb_number:

        response = (
            "I could not find an AWB number in your request. "
            "Please provide your AWB number, for example AWB123."
        )

        return {
            **state,
            "agent_response": response,
        }

    # Step 2: Call tracking tool
    tracking_result = track_shipment(
        awb_number
    )

    # Step 3: Shipment not found
    if not tracking_result["found"]:

        response = (
            f"I could not find any shipment information "
            f"for {awb_number}."
        )

        return {
            **state,
            "agent_response": response,
        }

    # Step 4: Get shipment data
    shipment_data = tracking_result["shipment"]

    # Step 5: Create LLM prompt
    prompt = shipment_prompt.invoke(
        {
            "user_input": user_input,
            "shipment_data": shipment_data,
        }
    )

    # Step 6: Ask LLM to generate response
    llm_response = llm.invoke(
        prompt
    )

    # Step 7: Return final response
    return {
        **state,
        "agent_response": llm_response.content,
    }