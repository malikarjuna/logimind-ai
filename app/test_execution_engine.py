from app.nodes.context_loader import context_loader
from app.nodes.execution_engine import execution_engine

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

# Load shipment and exception data
state = context_loader(state)

# Execute all planned tasks
result = execution_engine(state)

print("=" * 60)
print("TRACKING")
print("=" * 60)
print(result.get("tracking_response"))

print("\n" + "=" * 60)
print("EXCEPTION")
print("=" * 60)
print(result.get("exception_response"))

print("\n" + "=" * 60)
print("CUSTOMER")
print("=" * 60)
print(result.get("customer_response"))