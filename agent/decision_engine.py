import json

CAPABILITY_FILE = "capability_registry.json"

def load_capabilities():
    with open(CAPABILITY_FILE, "r") as f:
        capabilities = json.load(f)
    return capabilities

def decide(plan: dict) -> dict:
    capabilities = load_capabilities()
    platform = plan.get("platform")
    action = plan.get("action")

    #platform not known
    if platform not in capabilities:
        return {
            "status": "error",
            "message": f"Platform '{platform}' not recognized."
        }
    
    platform_capabilities = capabilities[platform]

    #platform not connected
    if platform_capabilities:
        if action == "write":
            return {
                "status": "reject",
                "message": f"Platform '{platform}' is not supported yet. Please contact admin to connect it."
            }
        else:
            return {
                "status" : "fallback",
                "message": f"Platform '{platform}' is not connected. I can try public infomation."
            }
        
    #platform connected -> allowed

    return{
        "status": "success",
        "platform": platform,
        "intent": plan.get("intent"),
        "action": action
    }
