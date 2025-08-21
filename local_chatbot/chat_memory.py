class ChatMemory:
    def __init__(self, window_size=3):
        """
        Keep a sliding window of last N exchanges
        """
        self.window_size = window_size
        self.memory = []

    def add_interaction(self, user_input, bot_response):
        self.memory.append(f"User: {user_input}\nBot: {bot_response}")
        if len(self.memory) > self.window_size:
            self.memory.pop(0)

    def get_context(self):
        """
        Return combined memory context
        """
        return "\n".join(self.memory)
