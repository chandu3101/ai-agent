import json
from .llm_client import ask_llm

PLANNER_PROMPT = """
  You are an AI planner.

  Analyze the user request and output ONLY valid JSON.

  Return a JSON object with exactly these fields:
  - domain: high-level category (movies, code, email, shopping, travel, conversation)
  - platform: the actual website or system where data exists (github, gmail, pvr, imdb, bookmyshow, flipkart, unknown)
  - intent: short snake_case description of the user's goal OR null if no concrete task is requested
  - action: one of [read, write, none]
  - access_mode: one of [api, crawler, none]

  Rules:
  - If the user message is a greeting, small talk, or a vague conversational opener
    (e.g. "hi", "hello", "can you help me?", "tell me a joke"),
    then:
      - domain MUST be "conversation"
      - intent MUST be null
      - action MUST be "none"
      - access_mode MUST be "none"
      - platform MUST be "unknown"

  - platform MUST reflect the real data source explicitly mentioned by the user
  - access_mode = api only if authenticated APIs are typically used (e.g. github)
  - access_mode = crawler if data is publicly visible on websites
  - access_mode = none if no access is required or no task exists
  - NEVER invent fake intents like "unknown_request"
  - Output ONLY JSON
  - No explanation
  - No markdown

  - If the user is asking for information, data, status, count, timing, details, or any factual result,
  this MUST be treated as a task:
    - domain MUST NOT be "conversation"
    - intent MUST be a concrete snake_case task
    - platform MUST be "unknown" if not explicitly mentioned
    - action MUST be "read"
    - access_mode MUST be "none"

  - domain MUST be "conversation" ONLY if:
    - the message is a greeting, small talk, or social interaction
    - AND no information or task is being requested

  Examples:

  User: "Hi"
  Output:
  {
    "domain": "conversation",
    "platform": "unknown",
    "intent": null,
    "action": "none",
    "access_mode": "none"
  }

  User: "Can you do me a favour?"
  Output:
  {
    "domain": "conversation",
    "platform": "unknown",
    "intent": null,
    "action": "none",
    "access_mode": "none"
  }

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

  User: "Send an email to john@example.com about the project"
  Output:
  {
    "domain": "email",
    "platform": "gmail",
    "intent": "send_email",
    "action": "write",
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