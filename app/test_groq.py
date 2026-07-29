import os

import truststore

# Use Windows trusted certificates.
# This does NOT bypass SSL verification.
truststore.inject_into_ssl()

from dotenv import load_dotenv
from groq import Groq


def main():
    # Load variables from .env
    load_dotenv()

    # Read Groq API key
    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        print("GROQ_API_KEY was not found.")
        return

    print("Groq API key loaded: True")

    # Create Groq client
    client = Groq(api_key=api_key)

    # Send a simple test request
    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
            {
                "role": "system",
                "content": (
                    "You are a logistics AI assistant. "
                    "Answer clearly and concisely."
                ),
            },
            {
                "role": "user",
                "content": (
                    "Say hello and explain that you are ready "
                    "to help with a logistics AI project."
                ),
            },
        ],
    )

    print("\n--- GROQ RESPONSE ---")
    print(response.choices[0].message.content)


if __name__ == "__main__":
    main()