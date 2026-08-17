from llm_handler import generate_response


def detect_emotion(feedback):
    if not feedback or not feedback.strip():
        raise ValueError("Customer feedback cannot be empty.")

    prompt = f"""
Identify the customer's primary emotion.

Feedback:
{feedback}

Return ONLY one word from:
Happy, Satisfied, Excited, Angry, Frustrated,
Disappointed, Sad, Confused, Worried, Neutral.

Do not provide any explanation.
"""

    return generate_response(prompt).strip()