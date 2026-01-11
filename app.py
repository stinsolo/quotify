from flask import Flask, render_template, request
import requests
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()
print("Groq key loaded:", bool(os.getenv("GROQ_API_KEY")))

app = Flask(__name__)

# Groq config
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
GROQ_URL = "https://api.groq.com/openai/v1/chat/completions"

headers = {
    "Authorization": f"Bearer {GROQ_API_KEY}",
    "Content-Type": "application/json"
}

@app.route("/", methods=["GET", "POST"])
def home():
    user_input = ""
    ai_output = ""

    if request.method == "POST":
        user_input = request.form.get("mood")

        data = {
            "model":  "llama-3.1-8b-instant",
            "messages": [
                {
                    "role": "user",
                    "content": f"Generate 3 short aesthetic quotes for the mood: {user_input}"
                }
            ],
            "temperature": 0.9
        }

        response = requests.post(
            GROQ_URL,
            headers=headers,
            json=data
        )

        # DEBUG OUTPUT (VERY IMPORTANT)
        print("Groq status:", response.status_code)
        print("Groq raw response:", response.text)

        if response.status_code == 200:
            ai_output = response.json()["choices"][0]["message"]["content"]
        else:
            ai_output = response.text

    return render_template(
        "index.html",
        mood=user_input,
        quote=ai_output
    )

if __name__ == "__main__":
    app.run(debug=True)
