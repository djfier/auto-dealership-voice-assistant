class ConversationMemory:
    def __init__(self, session_state: dict):
        self.state = session_state

    def update(self, key, value):
        self.state[key] = value

    def get(self, key):
        return self.state.get(key)

    def all(self):
        return self.state
