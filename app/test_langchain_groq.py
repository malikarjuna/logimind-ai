import os

import truststore
truststore.inject_into_ssl()

from dotenv import load_dotenv
from langchain_groq import ChatGroq


def main():

    load_dotenv()

    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        print("GROQ_API_KEY was not found.")
        return

    print("Groq API key loaded: True")

    llm = ChatGroq(
        model="openai/gpt-oss-20b",
        temperature=0,
        api_key=api_key,
    )

    response = llm.invoke(
        "You are a logistics AI assistant. "
        "Explain in one sentence what a shipment tracking agent does."
    )

    print("\n--- LANGCHAIN + GROQ RESPONSE ---")
    print(response.content)


if __name__ == "__main__":
    main()