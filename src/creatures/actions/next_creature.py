from src.creatures.actions.action import Action

# When a creature is finished their turn, delay the game before instantly passing to the next creature
class NextCreature(Action):
    def __init__(self, frames, turn_queue):
        super().__init__(frames)
        self.turn_queue = turn_queue

    def update(self, zone, creature):
        self.frames -= 1

    def kill(self, zone, creature):
        c = self.turn_queue.next()
        c.start_turn(zone)
