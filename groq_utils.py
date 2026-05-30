import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()


def call_groq(prompt: str, temperature: float = 0.3) -> str:
    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        return "Groq API key is missing. Add GROQ_API_KEY to your .env file."

    try:
        client = Groq(api_key=api_key)

        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[
                {
                    "role": "system",
                    "content": "You are a helpful AI travel planning assistant."
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=temperature
        )

        return response.choices[0].message.content

    except Exception as e:
        return f"Groq call failed: {e}"