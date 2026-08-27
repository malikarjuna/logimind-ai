from app.agents.shipment_agent import shipment_agent
from app.agents.exception_agent import exception_agent
from app.agents.customer_agent import customer_agent
from app.agents.fallback_agent import fallback_agent


AGENT_REGISTRY = {

    "track_shipment": shipment_agent,

    "investigate_exception": exception_agent,

    "notify_customer": customer_agent,

    "general_request": fallback_agent,

}