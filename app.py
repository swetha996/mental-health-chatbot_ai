from flask import Flask, render_template, request, jsonify, session
from chatbot_logic import get_response
import os
import secrets

app = Flask(__name__)
app.secret_key = secrets.token_hex(32)


@app.route("/")
def index():
    session.clear()
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()
    user_message = data.get("message", "").strip()

    if not user_message:
        return jsonify({"error": "empty message"}), 400

    # Carry session state across turns (fallback count, flags, etc.)
    chat_session = session.get("chat_session", {})
    response = get_response(user_message, chat_session)
    session["chat_session"] = chat_session

    return jsonify(response)


if __name__ == "__main__":
    app.run(debug=True, port=5000)
