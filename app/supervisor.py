from pydantic import BaseModel, Field
from langchain_core.prompts import ChatPromptTemplate

from app.state import LogisticsState
from app.llm import llm


# ==================================================
# 1. STRUCTURED SUPERVISOR DECISION
# ==================================================

class SupervisorDecision(BaseModel):

    intent: str = Field(
        description=(
            "The user's logistics intent. "
            "Must be one of: "
            "shipment_tracking, "
            "shipment_exception, "
            "customer_communication, "
            "unknown."
        )
    )

    selected_agent: str = Field(
        description=(
            "The agent responsible for handling the request. "
            "Must be one of: "
            "shipment_agent, "
            "exception_agent, "
            "customer_agent, "
            "none."
        )
    )


# ==================================================
# 2. STRUCTURED LLM
# ==================================================

structured_llm = llm.with_structured_output(
    SupervisorDecision
)


# ==================================================
# 3. SUPERVISOR PROMPT
# ==================================================

supervisor_prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """
You are the Supervisor of a logistics company AI system.

Your job is to understand the user's request and
route it to the correct specialist agent.

You can use the conversation history to understand
short follow-up messages.

For example:

Previous conversation:
User: Send a message to the customer about the delay.
Assistant: Please provide the AWB number.

Current user message:
AWB456

The correct intent is:
customer_communication

The correct agent is:
customer_agent

The user is continuing the previous request.

--------------------------------------------------

Use exactly these intent categories:

1. shipment_tracking

The user wants to know:
- shipment location
- shipment status
- delivery progress
- current location
- expected delivery

Route to:
shipment_agent


2. shipment_exception

The user wants to know:
- why a shipment is delayed
- why a shipment is stuck
- why a shipment failed
- why a shipment has a problem
- shipment exception information

Route to:
exception_agent


3. customer_communication

The user wants to:
- send a message to a customer
- prepare an email
- prepare an SMS
- notify a customer
- communicate shipment information to a customer

Route to:
customer_agent


4. unknown

The request is unrelated to supported logistics operations.

Route to:
none


Important:

Use conversation history when the current message
is a follow-up to the previous request.

Do not classify a short follow-up message such as
"AWB456" as unknown if the previous conversation
shows what the user wants to do with that AWB number.

Return only the structured decision.

Do not answer the user's question.

Do not generate a customer message.

Do not track shipments.

Your only job is classification and routing.
""",
        ),
        (
            "human",
            """
Conversation history:
{conversation_history}

Current user message:
{user_input}
""",
        ),
    ]
)


# ==================================================
# 4. SUPERVISOR NODE
# ==================================================

def supervisor(
    state: LogisticsState,
) -> LogisticsState:

    user_input = state["user_input"]

    conversation_history = state.get(
        "conversation_history",
        []
    )


    # ----------------------------------------------
    # Convert history into text
    # ----------------------------------------------

    history_text = "\n".join(
        conversation_history
    )


    # ----------------------------------------------
    # Create prompt
    # ----------------------------------------------

    prompt = supervisor_prompt.invoke(
        {
            "conversation_history": history_text,
            "user_input": user_input,
        }
    )


    # ----------------------------------------------
    # Ask LLM to classify
    # ----------------------------------------------

    decision = structured_llm.invoke(
        prompt
    )


    # ----------------------------------------------
    # Update state
    # ----------------------------------------------

    return {
        **state,
        "intent": decision.intent,
        "selected_agent": decision.selected_agent,
    }