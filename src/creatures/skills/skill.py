from src.main.messages import get_messages
from src.creatures.actions.action_handler import add_action

# All that a skill is is a way for a creature to spawn an action in the game
# Example: A fireball skill spawns a damaging explosion animation on a set of tiles based on a target
class Skill:
    def __init__(self, name, cost=1, range=3, cooldown=3):
        self.name = name
        self.cost = cost       # AP Cost
        self.range = range
        self.cooldown = cooldown   # Number of turns
        self.turns_left = 0

        self.sprite = None
        self.target_area = None         # If None, it is single target

        self.spawn_action_func = None   # Function that spawns the required action, must return a new Action
        self.can_use_func = None        # Optional: Function to determine it the skill can be used, after being selected and targeted (ie. need valid target)

    def set_sprite(self, sprite):
        self.sprite = sprite

    def can_select(self, creature):
        if self.turns_left > 0:
            get_messages().new_combat(f"Skill on cooldown ({str(self.turns_left)}).")
            return False
        if creature.ap < self.cost:
            get_messages().new_combat(f"Not enough AP ({creature.ap} < {self.cost}).")
            return False
        return True

    def can_use(self, caster, target_tile, zone):
        if zone.tile_distance(caster.tile, target_tile) > self.range:
            get_messages().new_combat(f"Target out of range.")  # TEMP
            return False
        if not self.can_use_func:
            return True
        if not self.target_area:
            target_list = [target_tile]
        return self.can_use_func(caster, target_list, zone)

    def update(self):
        self.turns_left = max(0, self.turns_left - 1)

    def use(self, caster, target_tile, zone):
        if not self.target_area:
            target_list = [target_tile]
        else:
            target_list = self.target_area.get_tiles(target_tile)
        caster.ap -= self.cost
        add_action(self.spawn_action_func(caster, target_tile, target_list, zone))
        self.turns_left = self.cooldown
