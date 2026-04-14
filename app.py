import os
from dotenv import load_dotenv
from flask import Flask, render_template, request, jsonify
from groq import Groq

load_dotenv()

app = Flask(__name__)

client = Groq(api_key=os.getenv("GROQ_API_KEY"))
MODEL = os.getenv("MODEL_NAME")

SYSTEM_PROMPT = "You are an IT automation assistant that helps with Python, PowerShell, Azure, and troubleshooting."
MAX_HISTORY = 10


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():
    data = request.json
    user_message = data.get("message", "")
    history = data.get("history", [])

    messages = [{"role": "system", "content": SYSTEM_PROMPT}] + history
    messages.append({"role": "user", "content": user_message})

    response = client.chat.completions.create(model=MODEL, messages=messages)
    reply = response.choices[0].message.content

    updated_history = history + [
        {"role": "user", "content": user_message},
        {"role": "assistant", "content": reply},
    ]

    # trim to keep last MAX_HISTORY messages (excluding system prompt)
    if len(updated_history) > MAX_HISTORY:
        updated_history = updated_history[-MAX_HISTORY:]

    return jsonify({"reply": reply, "history": updated_history})


if __name__ == "__main__":
    app.run(debug=True)