import json
import os
from config import HISTORY_FILE, MAX_MESSAGES

class Storage:
    def __init__(self):
        self.messages = []
        self.ids = set()
        self.load()

    def load(self):
        if os.path.exists(HISTORY_FILE):
            try:
                with open(HISTORY_FILE, "r", encoding="utf-8") as f:
                    self.messages = json.load(f)
                self.ids = {m["id"] for m in self.messages}
            except:
                self.messages = []
                self.ids = set()

    def save(self):
        os.makedirs(os.path.dirname(HISTORY_FILE), exist_ok=True)
        with open(HISTORY_FILE, "w", encoding="utf-8") as f:
            json.dump(self.messages[-MAX_MESSAGES:], f, ensure_ascii=False, indent=2)

    def add_message(self, msg):
        if msg["id"] in self.ids:
            return False
        self.messages.append(msg)
        self.ids.add(msg["id"])
        if len(self.messages) > MAX_MESSAGES:
            removed = self.messages.pop(0)
            self.ids.discard(removed["id"])
        self.save()
        return True

    def get_messages(self):
        return self.messages[-MAX_MESSAGES:]