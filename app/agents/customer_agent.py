import re

from langchain_core.prompts import ChatPromptTemplate

from app.state import LogisticsState
from app.tools.tracking_tool import track_shipment
from app.tools.exception_tool import investigate_exception
from app.llm import llm


# ==================================================
# 1. EXTRACT AWB NUMBER
# ==================================================

def extract_awb_number(
    text: str
):

    if not text:
        return None

    match = re.search(
        r"\bAWB\d+\b",
        text.upper()
    )

    if match:
        return match.group(0)

    return None


# ==================================================
# 2. FIND AWB FROM CONVERSATION
# ==================================================

def find_awb_number(
    state: LogisticsState
):

    # ----------------------------------------------
    # First: Check current user message
    # ----------------------------------------------

    user_input = state.get(
        "user_input",
        ""
    )

    awb_number = extract_awb_number(
        user_input
    )

    if awb_number:
        return awb_number


    # ----------------------------------------------
    # Second: Check already stored AWB
    # ----------------------------------------------

    stored_awb = state.get(
        "awb_number"
    )

    if stored_awb:
        return stored_awb


    # ----------------------------------------------
    # Third: Search conversation history
    # ----------------------------------------------

    conversation_history = state.get(
        "conversation_history",
        []
    )

    for message in reversed(
        conversation_history
    ):

        awb_number = extract_awb_number(
            message
        )

        if awb_number:
            return awb_number


    # ----------------------------------------------
    # AWB not found
    # ----------------------------------------------

    return None


# ==================================================
# 3. CUSTOMER MESSAGE PROMPT
# ==================================================

customer_prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """
You are a professional logistics customer
communication assistant.

Your job is to prepare a clear and professional
customer message using ONLY the shipment and
exception information provided.

Rules:

1. Never invent shipment information.

2. Never invent a location.

3. Never invent a delivery date.

4. Never invent an exception reason.

5. If the shipment is delayed and exception information
   is available, clearly explain the reason for the delay.

6. If there is no exception information, do not invent
   a reason for the delay.

7. Keep the message professional and polite.

8. The output should be ready to send to the customer.

9. Do not explain your reasoning.

10. Do not mention that you are an AI.

Use the provided information to create the message.
""",
        ),
        (
            "human",
            """
User request:

{user_input}


Shipment information:

{shipment_data}


Exception information:

{exception_data}
""",
        ),
    ]
)


# ==================================================
# 4. CUSTOMER AGENT
# ==================================================

def customer_agent(
    state: LogisticsState,
) -> LogisticsState:

    user_input = state.get(
        "user_input",
        ""
    )


    # ----------------------------------------------
    # Step 1: Find AWB number
    # ----------------------------------------------

    awb_number = find_awb_number(
        state
    )


    # ----------------------------------------------
    # Step 2: AWB not found
    # ----------------------------------------------

    if not awb_number:

        response = (
            "I can help prepare the customer message, "
            "but I need the shipment AWB number first. "
            "Please provide the AWB number, for example AWB456."
        )

        return {
            **state,
            "agent_response": response,
            "pending_request": "customer_communication",
        }


    # ----------------------------------------------
    # Step 3: Get shipment information
    # ----------------------------------------------

    tracking_result = track_shipment(
        awb_number
    )


    # ----------------------------------------------
    # Step 4: Shipment not found
    # ----------------------------------------------

    if not tracking_result["found"]:

        response = (
            f"I could not find shipment information "
            f"for {awb_number}."
        )

        return {
            **state,
            "agent_response": response,
            "awb_number": awb_number,
        }


    # ----------------------------------------------
    # Step 5: Get shipment data
    # ----------------------------------------------

    shipment_data = tracking_result[
        "shipment"
    ]


    # ----------------------------------------------
    # Step 6: Get exception information
    # ----------------------------------------------

    exception_result = investigate_exception(
        awb_number
    )


    if exception_result["found"]:

        exception_data = exception_result[
            "exception"
        ]

    else:

        exception_data = (
            "No exception information is available "
            "for this shipment."
        )


    # ----------------------------------------------
    # Step 7: Create LLM prompt
    # ----------------------------------------------

    prompt = customer_prompt.invoke(
        {
            "user_input": user_input,
            "shipment_data": shipment_data,
            "exception_data": exception_data,
        }
    )


    # ----------------------------------------------
    # Step 8: Generate customer message
    # ----------------------------------------------

    llm_response = llm.invoke(
        prompt
    )


    # ----------------------------------------------
    # Step 9: Return updated state
    # ----------------------------------------------

    return {
        **state,
        "agent_response": llm_response.content,
        "awb_number": awb_number,
        "pending_request": "",
    }