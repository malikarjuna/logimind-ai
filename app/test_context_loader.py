from app.nodes.context_loader import context_loader


state = {
    "user_input": "Where is AWB456?",
    "awb_number": "AWB456",
}

result = context_loader(state)

print(result)