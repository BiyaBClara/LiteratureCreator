from groq import Groq
import config

client = Groq(api_key=config.GROQ_API_KEY)

chat_completion = client.chat.completions.create(
    messages=[
        {"role": "system", "content": "You are a helpful AI."},
        {"role": "user", "content": "Hello, Groq AI!"}
    ],
    model="llama-3.1-8b-instant",
)

print(chat_completion.choices[0].message.content)
