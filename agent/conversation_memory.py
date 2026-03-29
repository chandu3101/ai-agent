#conversation_memory.py

_conversation_state = {}

def get_state(session_id: str):
    return _conversation_state.get(session_id)

def set_state(session_id: str, state: dict):
    _conversation_state[session_id] = state

def clear_state(session_id: str):
    if session_id in _conversation_state:
        del _conversation_state[session_id]

def update_state(session_id: str, key: str, value):
    if session_id not in _conversation_state:
        _conversation_state[session_id] = {}
    _conversation_state[session_id][key] = value