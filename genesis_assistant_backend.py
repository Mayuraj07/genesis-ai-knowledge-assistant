from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
from rag import ask_question

app = Flask(__name__)
CORS(app)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/health")
def health():
    return jsonify({
        "status": "running"
    })


@app.route("/query", methods=["POST"])
def query():

    data = request.get_json()

    question = data.get("question", "").strip()

    if not question:

        return jsonify({
            "answer": "Please enter a question."
        })

    result = ask_question(question)

    return jsonify(result)


if __name__ == "__main__":
    app.run(debug=True, port=5050)