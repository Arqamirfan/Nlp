import os
from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
from nlp import process_text

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

app = Flask(
    __name__,
    template_folder=os.path.join(BASE_DIR, "templates"),
    static_folder=os.path.join(BASE_DIR, "static")
)

CORS(app)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/speech-to-text", methods=["POST"])
def speech_to_text():
    data = request.get_json()
    text = data.get("text", "")

    response = process_text(text)

    return jsonify({
        "text": text,
        "response": response
    })


if __name__ == "__main__":
    app.run(debug=True)
