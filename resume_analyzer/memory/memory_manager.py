import json
import os
from utils.constants import HISTORY_DIR
from utils.helpers import load_json, save_json

class MemoryManager:
    def __init__(self, session_id="default"):
        self.session_id = session_id
        self.memory_file = os.path.join(HISTORY_DIR, f"{session_id}_memory.json")
        self.memory = load_json(self.memory_file)
        if not self.memory:
            self.memory = {
                "chat_history": [],
                "user_preferences": {
                    "goals": [],
                    "roles": [],
                    "tech": []
                }
            }

    def add_message(self, role, content):
        self.memory["chat_history"].append({"role": role, "content": content})
        self.save()

    def update_preference(self, key, value):
        if key in self.memory["user_preferences"]:
            if value not in self.memory["user_preferences"][key]:
                self.memory["user_preferences"][key].append(value)
                self.save()

    def get_context_string(self):
        prefs = self.memory.get("user_preferences", {})
        context = []
        if prefs.get("goals"): context.append(f"Goals: {', '.join(prefs['goals'])}")
        if prefs.get("roles"): context.append(f"Preferred Roles: {', '.join(prefs['roles'])}")
        if prefs.get("tech"): context.append(f"Preferred Tech: {', '.join(prefs['tech'])}")
        
        return "\n".join(context)

    def save(self):
        save_json(self.memory, self.memory_file)

    def clear(self):
        self.memory = {
            "chat_history": [],
            "user_preferences": {
                "goals": [],
                "roles": [],
                "tech": []
            }
        }
        self.save()
