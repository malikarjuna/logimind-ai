from app.nodes.conversation_context import conversation_context
from app.memory.conversation_memory import MEMORY

MEMORY["last_awb"] = "AWB456"
MEMORY["last_plan"] = ["investigate_exception"]
MEMORY["conversation"] = [
    {
        "user": "Where is AWB456?",
        "assistant": "Shipment is in Bangalore.",
    },
    {
        "user": "Why is it delayed?",
        "assistant": "Sorting delay.",
    },
]

state = {
    "user_input": "When will it arrive?"
}

print(
    conversation_context(state)
)