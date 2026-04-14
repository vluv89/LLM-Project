import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")
model = os.getenv("MODEL_NAME")

client = Groq(api_key=api_key)

MAX_HISTORY = 10

print("AI Assistant Ready (type 'exit' to quit)\n")

messages = [
    {
        "role": "system",
        "content": "You are an IT automation assistant that helps with Python, PowerShell, Azure, and troubleshooting."
    }
]

while True:

    prompt = input("You: ")

    if prompt.lower() == "exit":
        print("Goodbye!")
        break

    # store user message
    messages.append({"role": "user", "content": prompt})

    response = client.chat.completions.create(
        model=model,
        messages=messages
    )

    reply = response.choices[0].message.content

    print("\nAI:")
    print(reply)
    print()

    # store AI response
    messages.append({"role": "assistant", "content": reply})

    # trim conversation memory
    if len(messages) > MAX_HISTORY:
        messages = [messages[0]] + messages[-MAX_HISTORY:]


