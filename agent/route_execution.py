from llm_client import ask_llm
from executor.public_search_executor import search_public_info
from execution_registry import is_api_implemented, get_api_message


def route_execution(user_message, plan_result, decision):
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
        return {
            "reply": "MCP execution will happen here",
            "source": f"mcp:{platform}",
            "plan": plan_result
        }
    
    return {
        "reply": "Unable to route the request.",
        "source": "system",
    }