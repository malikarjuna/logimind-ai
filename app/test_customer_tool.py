from app.tools.shipment_tool import get_shipment
from app.tools.exception_tool import get_exception
from app.tools.customer_tool import create_email

print("=" * 50)
print("Shipment Tool")
print("=" * 50)
print(get_shipment("AWB456"))

print()

print("=" * 50)
print("Exception Tool")
print("=" * 50)
print(get_exception("AWB456"))

print()

print("=" * 50)
print("Customer Tool")
print("=" * 50)
print(create_email("AWB456"))