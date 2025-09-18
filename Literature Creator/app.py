from flask import Flask, request, jsonify, render_template
from groq import Groq
import config

app = Flask(__name__)

# Initialize Groq client
client = Groq(api_key=config.api_key)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/rewrite", methods=["POST"])
def rewrite():
    data = request.json
    user_text = data.get("text", "")
    style = data.get("style", "Neutral")

    system_prompt = f"You are an AI that rewrites text in the style of {style}. Keep meaning intact but fully adopt the {style} voice."

    try:
        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",  # stable Groq model
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_text}
            ],
            temperature=0.7
        )
        rewritten_text = response.choices[0].message.content
        return jsonify({"result": rewritten_text})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(debug=True)
