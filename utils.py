def validate_feedback(feedback):
    """Validate customer feedback input."""

    if feedback is None:
        return False, "Feedback is required."

    feedback = feedback.strip()

    if not feedback:
        return False, "Please enter customer feedback."

    if len(feedback) < 3:
        return False, "Feedback is too short."

    return True, feedback


def clean_feedback(feedback):
    """Clean unnecessary spaces from feedback."""

    if not feedback:
        return ""

    return " ".join(feedback.strip().split())