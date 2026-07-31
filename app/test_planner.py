from app.nodes.planner import planner_node

from app.state import LogisticsState


questions = [

    "Where is AWB123?",

    "Why is AWB456 delayed?",

    "Send a message to the customer.",

    "Track AWB456 and notify customer.",

    "Track AWB456, investigate delay and notify customer."
]

for question in questions:

    state: LogisticsState = {

        "user_input": question

    }

    result = planner_node(state)

    print("=" * 50)

    print(question)

    print(result["plan"])