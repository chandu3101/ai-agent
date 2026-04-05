from ..llm_client import ask_llm

def search_public_info(query: str) -> str:
    prompt = f"""
You are a web research assistant.

Answer the question using ONLY publicly available information.

If real-time or live data is required, say clearly:
"I cannot access live data right now."

Question:
{query}
"""
    return ask_llm(prompt)