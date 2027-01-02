from random import shuffle
from src.creatures.creature import Alignment
from src.creatures.pathfinding import find_path

class BaseAI:
    def start_turn(self, creature, zone):
        pass

    def next_turn(self, creature, zone):
        # Run straight at the nearest player-controlled creature and attack them
        if creature.ap <= 0 and creature.movement_left <= 0:
            return False

        all_creatures = zone.get_creatures()
        shuffle(all_creatures)
        creatures = sorted(
            [c for c in all_creatures if c.alignment == Alignment.PLAYER],
            key=lambda c: zone.tile_distance(creature.tile, c.tile), reverse=True
        )
        if not creatures:
            return False

        c = creatures[0]
        if zone.tile_distance(creature.tile, c.tile) == 1:
            # Attack if adjacent
            if creature.can_attack(c, zone):
                creature.queue_attack(c)
                return True
        else:
            # Move to be adjacent
            path = find_path(zone, creature.tile, c.tile)[1:creature.get_max_path_length()+1]
            if not path:
                return False
            creature.queue_movement(path)
            return True

        # Do not continue taking turns if we reach this point
        return False
