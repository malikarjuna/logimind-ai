import json

from langchain_core.prompts import ChatPromptTemplate

from app.llm import llm
from app.state import LogisticsState


planner_prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """
You are the Planner Agent for LogiMind AI.

Your responsibility is to decide which logistics tasks should be executed.

Available tasks:

- track_shipment
- investigate_exception
- notify_customer
- general_request

Always consider BOTH:

1. Current user request
2. Conversation context

Conversation context may contain:

- previous shipment AWB
- previous executed plan
- previous conversation history

Infer follow-up questions whenever possible.

Examples

User:
Where is AWB456?

Return:
["track_shipment"]


User:
Why is it delayed?

(previous shipment exists)

Return:
["investigate_exception"]


User:
When will it arrive?

(previous shipment exists)

Return:
["track_shipment"]


User:
Notify the customer.

(previous shipment exists)

Return:
["notify_customer"]


User:
Track AWB456, investigate delay and notify customer.

Return:
[
    "track_shipment",
    "investigate_exception",
    "notify_customer"
]


User:
Track shipment and notify customer.

Return:
[
    "track_shipment",
    "notify_customer"
]


User:
What is the weather today?

Return:
["general_request"]


IMPORTANT RULES

Return ONLY a JSON array.

Valid examples:

["track_shipment"]

["investigate_exception"]

["notify_customer"]

[
    "track_shipment",
    "investigate_exception"
]

[
    "track_shipment",
    "investigate_exception",
    "notify_customer"
]

["general_request"]

Do NOT return an object with a plan key.

Do NOT explain your answer.

Do NOT use Markdown.

Do NOT wrap the JSON inside code blocks.
"""
        ),
        (
            "human",
            """
Current User Question

{question}

Conversation Context

{context}
"""
        ),
    ]
)


def planner_node(
    state: LogisticsState,
) -> LogisticsState:

    print("\n===== PLANNER =====")

    print("Question:")
    print(state["user_input"])

    print("\nContext:")
    print(
        state.get(
            "conversation_context",
            {}
        )
    )

    prompt = planner_prompt.invoke(
        {
            "question": state["user_input"],
            "context": state.get(
                "conversation_context",
                {}
            ),
        }
    )

    response = llm.invoke(prompt)

    try:

        plan = json.loads(response.content)

        # Handle accidental object response
        if isinstance(plan, dict):
            plan = plan.get(
                "plan",
                ["general_request"],
            )

        # Safety check
        if not isinstance(plan, list):
            plan = ["general_request"]

    except Exception:

        print("\nPlanner returned invalid JSON:")
        print(response.content)

        plan = ["general_request"]

    state["plan"] = plan

    print("\nPlan:")
    print(plan)

    return state