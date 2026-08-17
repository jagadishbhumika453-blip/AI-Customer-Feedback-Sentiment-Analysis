from llm_handler import generate_response


def analyze_feedback(feedback):
    if not feedback or not feedback.strip():
        raise ValueError("Customer feedback cannot be empty.")

    prompt = f"""
Analyze this customer feedback:

{feedback}

Return ONLY these 5 lines:

Sentiment: Positive, Negative, or Neutral
Main Issue: 2-4 words
Summary: 2-4 words
Satisfaction Score: number from 1-10
Recommended Action: 2-4 words

Rules:
- Keep every answer very short.
- Main Issue must be 2-4 words.
- Summary must be 2-4 words.
- Recommended Action must be 2-4 words.
- Do not provide explanations.
- Do not add extra text.
"""

    return generate_response(prompt).strip()