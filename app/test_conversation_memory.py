from app.langgraph_workflow import build_logistics_graph

graph = build_logistics_graph()

queries = [

    "Where is AWB456?",

    "Why is it delayed?",

    "When will it arrive?",

    "Notify the customer.",

]

for q in queries:

    print("\n" + "=" * 60)
    print("USER:", q)

    result = graph.invoke(
        {
            "user_input": q
        }
    )

    print()
    print(result.get("final_response"))