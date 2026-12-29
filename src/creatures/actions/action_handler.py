_action_handler = None
def get_action_handler():
    global _action_handler
    if not _action_handler:
        _action_handler = ActionHandler()
    return _action_handler

def add_action(action):
    global _action_handler
    a = get_action_handler()
    a.add_action(action)

# A list of actions (animations, queued effects) that need to be checked and updated every frame
class ActionHandler:
    def __init__(self):
        self.actions = []

    def update(self, zone, creature):
        for a in self.actions:
            a.update(zone, creature)
            if a.frames <= 0:
                a.kill(zone, creature)
        self.actions = [a for a in self.actions if a.frames > 0]

    def empty(self):
        return not self.actions

    def add_action(self, action):
        self.actions.append(action)
