import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

# Load environment variables
load_dotenv()

GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")


def get_llm():
    """Create and return the Gemini language model."""

    if not GOOGLE_API_KEY:
        raise ValueError(
            "GOOGLE_API_KEY is missing. Please add it to the .env file."
        )

    llm = ChatGoogleGenerativeAI(
        model="gemini-3.1-flash-lite",
        google_api_key=GOOGLE_API_KEY
    )

    return llm


def generate_response(prompt):
    """Send a prompt to Gemini and always return plain text."""

    llm = get_llm()

    response = llm.invoke(prompt)

    content = response.content

    # Newer Gemini responses may return content as a list
    if isinstance(content, list):

        text_parts = []

        for item in content:

            if isinstance(item, str):
                text_parts.append(item)

            elif isinstance(item, dict):
                if "text" in item:
                    text_parts.append(str(item["text"]))

        return "\n".join(text_parts).strip()

    return str(content).strip()