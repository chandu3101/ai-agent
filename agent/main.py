from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from llm_client import ask_llm
from planner import plan
from decision_engine import decide
from executor.public_search_executor import search_public_info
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
    plan_result = plan(user_message)

    decision = decide(plan_result)

    #Routing Logic based on decision

    #Reject (no access or forbidden)
    if decision["status"] == "reject":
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
    return {
        "reply": decision["message"],
        "source": "access_control"
    }

    # return {
    #     "plan": plan_result,
    #     "decision": decision
    # }
    #reply = ask_llm(user_message)
   # return {"reply": plan_result} #this is the temprorary reply until planner is fully functional
#this results in a json object you can check this in the network tab of the browser dev tools
#in the browser you cannot able to see the json object directly