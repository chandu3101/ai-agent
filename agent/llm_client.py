import os
from groq import Groq

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def ask_llm(user_message: str) -> str :
    try:
        response = client.chat.completions.create(
            model = "llama-3.1-8b-instant",
            messages = [
                {"role": "user", "content": user_message}
            ],
            temperature = 0
        )
        return response.choices[0].message.content
    except Exception as e:
        print("LLM Error:", e)
        return "Sorry, I am having trouble responding right now."