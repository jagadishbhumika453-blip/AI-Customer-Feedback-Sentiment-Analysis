import pandas as pd
import os


def load_feedback_from_csv(file_path):
    """
    Load customer feedback from a CSV file.

    The CSV file must contain a column named 'feedback'.
    """

    if not os.path.exists(file_path):
        raise FileNotFoundError("Feedback file was not found.")

    if not file_path.lower().endswith(".csv"):
        raise ValueError("Only CSV files are supported.")

    try:
        df = pd.read_csv(file_path)
    except Exception as e:
        raise ValueError(f"Unable to read CSV file: {e}")

    if "feedback" not in df.columns:
        raise ValueError(
            "CSV file must contain a column named 'feedback'."
        )

    # Remove empty feedback rows
    df = df.dropna(subset=["feedback"])

    # Convert feedback to strings
    df["feedback"] = df["feedback"].astype(str).str.strip()

    # Remove blank feedback
    df = df[df["feedback"] != ""]

    if df.empty:
        raise ValueError("The CSV file contains no valid feedback.")

    return df