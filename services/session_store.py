class SessionStore:
    def __init__(self):
        self.sessions = {}

    def get_memory(self, session_id: str):
        if session_id not in self.sessions:
            self.sessions[session_id] = {}
        return self.sessions[session_id]

    def clear(self, session_id: str):
        if session_id in self.sessions:
            del self.sessions[session_id]

session_store = SessionStore()
