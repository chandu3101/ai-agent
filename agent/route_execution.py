from .llm_client import ask_llm
from .executor.public_search_executor import search_public_info
from .execution_registry import is_api_implemented, get_api_message


from .agents.mail_agent import handle_mail_request
from .agents.github_agent import handle_github_request

def route_execution(user_message, session_id, plan_result, decision):
    #Reject
    if decision["status"] == "rejected":
        return {
            "reply": decision["message"],
            "source": "access_control",
            "plan": plan_result
        }
    
    #conversation
    if decision["status"] == "allow" and decision["execution_type"] == "converstion":
        reply = ask_llm(user_message)
        return {    
            "reply": reply,
            "source": "conversation",
            "plan": plan_result
        }
    
    #crawler
    if decision["status"] == "allow" and decision["execution_type"] == "crawler":
        public_answer = search_public_info(user_message)
        return {
            "reply": public_answer,
            "source": f"crawler:{decision['platform']}",
            "plan": plan_result
        }
    
    #API/MCP
    if(decision["status"] == "allow" and decision["execution_type"] == "api"):  
        platform = decision["platform"]
        if not is_api_implemented(platform):
            api_message = get_api_message(platform)
            return {
                "reply": api_message,
                "source": "api_integration",
                "plan": plan_result
            }
            
        # Agent Switcher
        if platform == "gmail":
             return handle_mail_request(user_message, session_id, plan_result)
        elif platform == "github":
             return handle_github_request(user_message, session_id, plan_result)
        else:
            return {
                "reply": f"Agent for {platform} is not yet built.",
                "source": f"mcp:{platform}",
                "plan": plan_result
            }
    
    return {
        "reply": "Unable to route the request.",
        "source": "system",
    }