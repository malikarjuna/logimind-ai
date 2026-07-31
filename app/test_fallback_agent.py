from app.agents.fallback_agent import fallback_agent


state = {
    "user_input": "What is the weather today?"
}

state = fallback_agent(state)

print("=" * 60)
print("FALLBACK RESPONSE")
print("=" * 60)
print(state["fallback_response"])