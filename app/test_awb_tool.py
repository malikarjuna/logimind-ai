from app.tools.awb_tool import extract_awb_number


test_inputs = [
    "Where is AWB123?",
    "Track awb456",
    "Why is AWB999 delayed?",
    "Send a message about AWB123.",
    "Where is my parcel?",
]


for user_input in test_inputs:

    awb_number = extract_awb_number(
        user_input
    )

    print(
        f"Input: {user_input}"
    )

    print(
        f"AWB: {awb_number}"
    )

    print("-" * 50)