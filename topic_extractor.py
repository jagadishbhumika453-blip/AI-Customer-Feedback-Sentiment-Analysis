from llm_handler import generate_response


def extract_topics(feedback):
    if not feedback or not feedback.strip():
        raise ValueError("Customer feedback cannot be empty.")

    prompt = f"""
Extract the most important keywords and topics.

Feedback:
{feedback}

Return exactly:

Keywords: 3-5 short words
Topics: 2-4 short words

Keep everything short.
Do not provide explanations.
"""

    return generate_response(prompt).strip()