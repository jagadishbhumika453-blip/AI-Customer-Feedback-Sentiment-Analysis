from flask import Flask, render_template, request, jsonify
from sentiment_analyzer import analyze_feedback
from emotion_detector import detect_emotion
from topic_extractor import extract_topics
from utils import validate_feedback, clean_feedback

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/analyze", methods=["POST"])
def analyze():

    try:
        data = request.get_json()

        if not data:
            return jsonify({
                "success": False,
                "error": "No feedback data received."
            }), 400

        feedback = data.get("feedback", "")

        # Validate input
        is_valid, message = validate_feedback(feedback)

        if not is_valid:
            return jsonify({
                "success": False,
                "error": message
            }), 400

        # Clean feedback
        feedback = clean_feedback(feedback)

        # AI analysis
        analysis = analyze_feedback(feedback)

        # Emotion
        emotion = detect_emotion(feedback)

        # Keywords and topics
        topics = extract_topics(feedback)

        return jsonify({
            "success": True,
            "feedback": feedback,
            "analysis": analysis,
            "emotion": emotion,
            "topics": topics
        })

    except Exception as e:
        print("Error:", e)

        return jsonify({
            "success": False,
            "error": "Unable to analyze the feedback. Please try again."
        }), 500


if __name__ == "__main__":
    app.run(debug=True)

