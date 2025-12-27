import json

EXECUTION_REGISTRY_FILE = "execution_registry.json"

def load_execution_registry():
    with open(EXECUTION_REGISTRY_FILE, "r") as f:
        registry = json.load(f)
    return registry

def is_api_implemented(platform: str) -> bool:
    registry = load_execution_registry()
    return(
        platform in registry.get("api", {}) and registry["api"][platform].get("implemented", False)
    )

def get_api_message(platform: str) -> str:
    registry = load_execution_registry()
    return registry.get("api", {}).get(platform, {}).get(
        "message", "This integration is not implemented yet."
    )
