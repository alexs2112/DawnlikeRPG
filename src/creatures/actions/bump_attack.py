import math
from src.main.constants import TILE_SIZE, FRAMERATE
from src.creatures.actions.action import Action

# Fast attack, perform the attack action, then slow retract to original position
class BumpAttack(Action):
    def __init__(self, creature, target):
        super().__init__(FRAMERATE * 0.5)
        self.max_frames = FRAMERATE * 0.5
        self.creature = creature
        self.target = target

        self.start_x = self.creature.x
        self.start_y = self.creature.y

        # Normalize distance vector
        dx = target.x - creature.x
        dy = target.y - creature.y
        distance = math.sqrt(dx**2 + dy**2)
        self.distance_x = (dx / distance) * TILE_SIZE * 0.33
        self.distance_y = (dy / distance) * TILE_SIZE * 0.33

        self.has_attacked = False

    def update(self, zone, creature):
        self.frames -= 1
        current = (self.max_frames - self.frames) / self.max_frames

        if current < 0.4:
            p = current / 0.4
            progress = p * p
        else:
            # Retract
            p = (current - 0.4) / 0.6
            progress = 1 - (p * p * (3 - 2 * p))
            if not self.has_attacked:
                self.has_attacked = True
                self.creature.attack(self.target)
        
        self.creature.x = self.start_x + self.distance_x * progress
        self.creature.y = self.start_y + self.distance_y * progress

    def kill(self, zone, creature):
        self.creature.x = self.start_x
        self.creature.y = self.start_y
