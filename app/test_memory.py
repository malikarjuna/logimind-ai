from app.langgraph_workflow import build_logistics_graph

graph = build_logistics_graph()

questions = [
    "Where is AWB456?",
    "Why is it delayed?",
]

state = {}

for question in questions:

    print("\n" + "=" * 60)
    print("USER")
    print("=" * 60)
    print(question)

    state["user_input"] = question

    state = graph.invoke(state)

    print("\n" + "=" * 60)
    print("BOT")
    print("=" * 60)
    print(state["agent_response"])