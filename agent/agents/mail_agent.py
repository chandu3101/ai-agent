import json
import os
import sys

# Add the parent directory to sys.path to allow importing from the main agent module
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from llm_client import ask_llm
from conversation_memory import get_state, set_state, clear_state, update_state
# Import gmail mcp
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from mcp_servers.gmail_server import send_email_mcp


MAIL_EXTRACTION_PROMPT = """
You are an AI assistant tasked with extracting email details from a user's message.
Extract the "to" (email address or name), "subject", and "body" if they are present.
If a piece of information is missing, set its value to null.

CRITICAL RULES:
1. Do NOT extract intent phrases like "send an email", "send a mail", or "I want to send an email" as the "to", "subject", or "body" value.
2. If the user only expresses the intent to send an email but provides no actual recipient, subject, or body, you MUST return null for all fields.
3. The user might be answering a previous system prompt. If the `context` shows a parameter is null, and the user's message is short (like a name, email, or a phrase), assume they are providing the missing parameter! For example, if "subject" is null and the user says "Meeting notes", then "subject" is "Meeting notes".

Respond ONLY with a JSON object. No markdown formatting, no explanations.

Current extracted parameters context:
{context}

User's latest message: "{message}"

Return JSON ONLY:
{{
  "to": "...",
  "subject": "...",
  "body": "..."
}}
"""

def handle_mail_request(user_message: str, session_id: str, plan_result: dict = None):
    # 1. Look up any existing state for this session
    state = get_state(session_id) or {}
    
    # We maintain a specific context for mail agent parameters
    extracted_params = state.get("mail_params", {
        "to": None,
        "subject": None,
        "body": None
    })
    
    # Optionally prefix the message with the expected field to give the LLM explicit context
    user_message_to_llm = user_message
    if state.get("type") == "missing_parameter" and state.get("asking_for"):
        user_message_to_llm = f"{state.get('asking_for')}: {user_message}"

    # 2. Ask LLM to extract new info based on user message and current context
    prompt = MAIL_EXTRACTION_PROMPT.format(
        context=json.dumps(extracted_params),
        message=user_message_to_llm
    )
    
    response = ask_llm(prompt)
    try:
        new_params = json.loads(response.strip().strip('`').strip('json'))
        # Update our parameters if they are found (and not null strings like "none")
        if new_params.get("to") and new_params.get("to").lower() != "null": 
            extracted_params["to"] = new_params.get("to")
        if new_params.get("subject") and new_params.get("subject").lower() != "null": 
            extracted_params["subject"] = new_params.get("subject")
        if new_params.get("body") and new_params.get("body").lower() != "null": 
            extracted_params["body"] = new_params.get("body")
    except Exception as e:
        print(f"Error parsing LLM response in Mail Agent: {e}")
        pass # proceed with existing params
        
    # 3. Check for missing required parameters
    if not extracted_params.get("to"):
        # We need state tracking
        if state.get("type") != "missing_parameter": # only clear/reset if this is fresh
             update_state(session_id, "type", "missing_parameter")
        update_state(session_id, "agent", "mail")
        update_state(session_id, "mail_params", extracted_params)
        update_state(session_id, "asking_for", "to")
        return {
            "reply": "Who would you like to send this email to?",
            "source": "mail_agent",
            "plan": plan_result
        }
        
    if not extracted_params.get("subject"):
        update_state(session_id, "type", "missing_parameter")
        update_state(session_id, "agent", "mail")
        update_state(session_id, "mail_params", extracted_params)
        update_state(session_id, "asking_for", "subject")
        return {
            "reply": "What should be the subject of the email?",
            "source": "mail_agent",
            "plan": plan_result
        }
    
    if not extracted_params.get("body"):
        update_state(session_id, "type", "missing_parameter")
        update_state(session_id, "agent", "mail")
        update_state(session_id, "mail_params", extracted_params)
        update_state(session_id, "asking_for", "body")
        return {
            "reply": "Please provide the body of the email?",
            "source": "mail_agent",
            "plan": plan_result
        }
        
    # Optional: use default if body missing
    #body = extracted_params.get("body") or "Sent from Personal Agentic System"
        
    # 4. We have all parameters! Execute the MCP tool.
    mcp_result = send_email_mcp(
        to=extracted_params["to"],
        subject=extracted_params["subject"],
        body=extracted_params["body"]
    )
    
    # Clear the temporary state
    clear_state(session_id)
    
    return {
        "reply": mcp_result["message"],
        "source": "mcp:gmail",
        "plan": plan_result,
        "details": mcp_result
    }
