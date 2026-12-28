import pygame
from enum import Enum

class MessageType(Enum):
    EXPLORE = "EXPLORE"
    COMBAT = "COMBAT"
    DIALOGUE = "DIALOGUE"

_messages = None
def get_messages():
    global _messages
    if not _messages:
        _messages = Messages()
    return _messages

class Messages:
    def __init__(self):
        self.messages = {
            MessageType.EXPLORE: [],
            MessageType.COMBAT: [],
            MessageType.DIALOGUE: [],
        }

    def new(self, type, text):
        self.messages[type].append((pygame.time.get_ticks(), text))
        print(f"[{type.value}]  {text}")

    def new_explore(self, text):
        self.new(MessageType.EXPLORE, text)

    def new_combat(self, text):
        self.new(MessageType.COMBAT, text)

    def new_dialogue(self, text):
        self.new(MessageType.DIALOGUE, text)

    def get_recent(self, type=None, time_range=3000):
        cutoff = pygame.time.get_ticks() - time_range
        types = self.messages.keys() if type is None else [type]

        messages = [
            (time, text)
            for message_type in types
            for time, text in self.messages.get(message_type, [])
            if time >= cutoff
        ]
        return [text for _, text in sorted(messages, reverse=True)]
