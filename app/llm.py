import os

import truststore

from dotenv import load_dotenv
from langchain_groq import ChatGroq


# --------------------------------------------------
# SSL certificate handling
# --------------------------------------------------
# Uses the Windows trusted certificate store.
# This does NOT disable SSL verification.
truststore.inject_into_ssl()


# --------------------------------------------------
# Load environment variables
# --------------------------------------------------

load_dotenv()


# --------------------------------------------------
# Get Groq API key
# --------------------------------------------------

GROQ_API_KEY = os.getenv("GROQ_API_KEY")


if not GROQ_API_KEY:
    raise ValueError(
        "GROQ_API_KEY was not found. "
        "Please check your .env file."
    )


# --------------------------------------------------
# Create shared LLM
# --------------------------------------------------

llm = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0,
    api_key=GROQ_API_KEY,
)