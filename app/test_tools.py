from app.tools.shipment_tool import get_shipment
from app.tools.exception_tool import get_exception

print("=" * 50)
print("Shipment")
print("=" * 50)
print(get_shipment("AWB456"))

print()

print("=" * 50)
print("Exception")
print("=" * 50)
print(get_exception("AWB456"))