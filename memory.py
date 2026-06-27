class MeetingMemory:
    def __init__(self):
        self.history = []

    def add(self, summary):
        self.history.append(summary)

    def get_context(self):
        return "\n".join(self.history[-2:])