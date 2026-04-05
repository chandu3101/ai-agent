from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .llm_client import ask_llm
from .planner import plan
from .decision_engine import decide
from .executor.public_search_executor import search_public_info
from .execution_registry import is_api_implemented, get_api_message
from .conversation_memory import get_state, set_state, clear_state
from .route_execution import route_execution
app = FastAPI()

# Allow React to talk to Python
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def health():
    return {"status": "Backend running mission 0 is complete"}

@app.post("/chat")
def chats(payload: dict):
    user_message = payload["message"]
    session_id = "default" #later I will place the real session id or with the userID
    pending_state = get_state(session_id)

    if pending_state and pending_state.get("type") == "platform":
        original_plan = pending_state.get("original_plan")

        #patching the plan with the user's answer
        patched_plan = original_plan.copy()
        patched_plan["platform"] = user_message.lower().strip()

        clear_state(session_id)
        
        decision = decide(patched_plan)

        return route_execution(user_message, session_id, patched_plan, decision)

    # Handle missing parameter states by bypassing the planner and going straight to the agent
    if pending_state and pending_state.get("type") == "missing_parameter":
        agent_type = pending_state.get("agent")
        if agent_type == "mail":
            from .agents.mail_agent import handle_mail_request
            return handle_mail_request(user_message, session_id, plan_result=None)
        elif agent_type == "github":
            from .agents.github_agent import handle_github_request
            return handle_github_request(user_message, session_id, plan_result=None)
    
    plan_result = plan(user_message)

    decision = decide(plan_result)

    #Routing Logic based on decision

    #Reject (no access or forbidden)
    if decision["status"] == "rejected":
        return {
            "reply": decision["message"],
            "source": "access_control",
            "plan": plan_result
        }
    
    #Allow for crawler access
    if decision["status"] == "allow" and decision["execution_type"] == "crawler":
        public_answer = search_public_info(user_message)
        return {
            "reply": public_answer,
            "source": f"crawler:{decision['platform']}",
            "plan": plan_result
        }
    
    #Allow for API access but API integration not done yet
    if(decision["status"] == "allow" and decision["execution_type"] == "api"):  
        platform = decision["platform"]
        if not is_api_implemented(platform):
            api_message = get_api_message(platform)
            return {
                "reply": api_message,
                "source": "api_integration",
                "plan": plan_result
            }
        
        if platform == "gmail":
            from .agents.mail_agent import handle_mail_request
            return handle_mail_request(user_message, session_id, plan_result)
        elif platform == "github":
            from .agents.github_agent import handle_github_request
            return handle_github_request(user_message, session_id, plan_result)
            
        return {
            "reply": f"Agent for {platform} is not yet built.",
            "source": f"mcp:{platform}",
            "plan": plan_result
        }
    
        # small talk realted to chit chat and all
    if decision["status"] == "allow" and decision["execution_type"] == "converstion":   
        reply = ask_llm(user_message)
        return {
            "reply": reply,
            "source": "conversation",
            "plan": plan_result
        }
    
    if decision["status"] == "needs_clarification":
        set_state(session_id, {
            "type" : decision.get("clarification_type"),
            "original_plan": decision.get("original_plan")
        })
        return {
            "reply": decision["message"],
            "clarification:" : {
                "type": decision["clarification_type"],
                "options": decision["options"]
            },
            "plan": plan_result
        }
    
    return{
        "reply": "Unable to process the request.",
        "source": "system"
    }
    



    # return {
    #     "plan": plan_result,
    #     "decision": decision
    # }
    #reply = ask_llm(user_message)
   # return {"reply": plan_result} #this is the temprorary reply until planner is fully functional
#this results in a json object you can check this in the network tab of the browser dev tools
#in the browser you cannot able to see the json object directly