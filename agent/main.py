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

    if decision["status"] == "allow":
        return {
            "reply": "Allowed — MCP execution will happen here later",
            "plan": plan_result
        }

    if decision["status"] == "fallback":
        public_answer = search_public_info(user_message)
        return {
            "reply": public_answer,
            "source": "public_information"
        }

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