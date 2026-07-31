from app.nodes.context_loader import context_loader
from app.nodes.execution_engine import execution_engine
from app.nodes.response_builder import response_builder

state = {
    "user_input": (
        "Track AWB456, investigate delay and notify customer."
    ),
    "awb_number": "AWB456",
    "plan": [
        "track_shipment",
        "investigate_exception",
        "notify_customer",
    ],
}

state = context_loader(state)

state = execution_engine(state)

state = response_builder(state)

print("=" * 60)
print("FINAL RESPONSE")
print("=" * 60)
print(state["final_response"])