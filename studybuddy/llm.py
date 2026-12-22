import os

from dotenv import load_dotenv
from langchain_groq import ChatGroq


# Load environment variables from .env
load_dotenv()


def get_llm(
    temperature: float = 0.3,
    model: str = "openai/gpt-oss-20b"
):
    """
    Initialize and return a Groq chat model.

    Args:
        temperature: Controls response randomness.
        model: Groq model identifier.

    Returns:
        ChatGroq: Initialized chat model.
    """

    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        raise ValueError(
            "GROQ_API_KEY is missing. "
            "Please configure it in your .env file."
        )

    llm = ChatGroq(
        model=model,
        temperature=temperature,
        max_tokens=1000,
        api_key=api_key
    )

    return llm