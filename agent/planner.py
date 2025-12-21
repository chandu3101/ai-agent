import json
from llm_client import ask_llm

PLANNER_PROMPT = """
You are an AI planner.

Your job is to analyze the user input and output ONLY valid JSON.

Return a JSON object with exactly these fields:
- platform: one of [github, gmail, bookmyshow, unknown]
- intent: short snake_case string describing the action
- action: one of [read, write]

Rules:
- Output ONLY JSON
- No explanation
- No markdown
- No extra text

Examples:

User: "How many pull requests are assigned to me?"
Output:
{
  "platform": "github",
  "intent": "get_assigned_prs",
  "action": "read"
}

User: "Book 2 tickets on BookMyShow"
Output:
{
  "platform": "bookmyshow",
  "intent": "book_tickets",
  "action": "write"
}
"""

def plan(user_input: str) -> dict:
    prompt = f"{PLANNER_PROMPT}\n\nUser: \"{user_input}\"\nOutput:"
    response = ask_llm(prompt)
    try:
        plan = json.loads(response)
        return plan
    except json.JSONDecodeError:
        return {
            "platform": "unknown",
            "intent": "unknown_intent",
            "action": "read"
        }