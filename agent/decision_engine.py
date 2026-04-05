import json
import os
from .platform_suggester import suggest_platforms

CAPABILITY_FILE = os.path.join(os.path.dirname(__file__), "capability_registry.json")


def load_capabilities():
    with open(CAPABILITY_FILE, "r") as f:
        capabilities = json.load(f)
    return capabilities

def decide(plan: dict) -> dict:
    access_mode = plan.get("access_mode")
    platform = plan.get("platform")
    action = plan.get("action")
    intent = plan.get("intent")


#===============================================================================================
    # no intent just small talk
#===============================================================================================

    if not intent:
        return {
            "status": "allow",
            "execution_type": "converstion",
            "conversation_type": "open_ended",
            "intent": intent
        }

#===============================================================================================
    # platform is not identified
#===============================================================================================

    if plan.get("intent") and platform in ["unknown", None]:
        return {
            "status": "needs_clarification",
            "message": "From which platform do you want to get this information.",
            "clarification_type": "platform",
            "options" : suggest_platforms(domain=plan.get("domain")),
            "original_plan": plan
        }


#===============================================================================================
    # web search or web crawler rules
#===============================================================================================

    #Crawler access is allowed for read actions
    if access_mode == "crawler":
        if action == "write":
            return {
                "status": "rejected",
                "message": f"Write actions are not allowed via crawler on {platform}."
            }
        return{
            "status": "allow",
            "execution_type": "crawler",
            "platform": platform,
            "intent": plan.get("intent")
        }
    
#===============================================================================================
    # api rules
#===============================================================================================
    #API access requires checking the capability registry
    capabilities = load_capabilities()

    # Check if platform is not in capabilities
    if platform not in capabilities:
        return {
            "status": "rejected",
            "message": f"Platform {platform} is not registered."
        }
    
    platform_cap = capabilities[platform]

    # Check if the platform is not connected
    if not platform_cap["connected"]:
        return {
            "status": "rejected",
            "message": f"Don't have access to platform: {platform}."
        }

    return {
        "status": "allow",
        "execution_type": "api",
        "platform": platform,
        "intent": plan.get("intent"),
        "action": action
    }