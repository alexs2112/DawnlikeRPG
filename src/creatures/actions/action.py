# Combat actions that demand the game wait for them
# Animations mostly
# Superclass to be overridden
class Action:
    def __init__(self, frames):
        self.frames = frames

    def update(self, zone, creature):
        pass

    def kill(self, zone, creature):
        pass

    def get_sprite(self):
        # Return values should not be scaled
        # return sprite, (pos)
        return None, (-1,-1)
