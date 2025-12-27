import json
from llm_client import ask_llm

PLANNER_PROMPT = """
You are an AI planner.

Analyze the user request and output ONLY valid JSON.

Return a JSON object with exactly these fields:
- domain: high-level category (movies, code, email, shopping, etc.)
- platform: the actual website or system where data exists (github, pvr, imdb, bookmyshow, flipkart, unknown)
- intent: short snake_case description of user goal
- action: one of [read, write]
- access_mode: one of [api, crawler, none]

Rules:
- platform MUST reflect the real data source mentioned by the user
- access_mode = api only if authenticated APIs are typically used (e.g. github)
- access_mode = crawler if data is publicly visible on websites
- access_mode = none if access is impossible
- Output ONLY JSON
- No explanation
- No markdown

Examples:

User: "Show Avatar movie timing at PVR Cinemas Bokaro"
Output:
{
  "domain": "movies",
  "platform": "pvr",
  "intent": "get_show_timings",
  "action": "read",
  "access_mode": "crawler"
}

User: "Tell me IMDb rating of Inception"
Output:
{
  "domain": "movies",
  "platform": "imdb",
  "intent": "get_movie_rating",
  "action": "read",
  "access_mode": "crawler"
}

User: "How many pull requests are assigned to me?"
Output:
{
  "domain": "code",
  "platform": "github",
  "intent": "get_assigned_prs",
  "action": "read",
  "access_mode": "api"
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