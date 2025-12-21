from llm_client import ask_llm

def search_public_info(query: str) -> str:
    prompt = f"""
You are allowed to answer ONLY using public information.

If real-time data is needed, say clearly:
"I cannot access live data."

Question:
{query}
"""
    return ask_llm(prompt)