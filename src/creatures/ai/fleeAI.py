import random
from src.creatures.ai.baseAI import BaseAI
from src.creatures.creature import Alignment

# If too close to an Enemy, run away
class FleeAI(BaseAI):
    def __init__(self, distance_threshold):
        self.distance_threshold = distance_threshold

    def next_turn(self, creature, zone):
        if creature.ap <= 0 and creature.movement_left <= 0:
            return False

        all_creatures = zone.get_creatures()
        random.shuffle(all_creatures)
        creatures = sorted(
            [c for c in all_creatures if c.alignment == Alignment.ENEMY],
            key=lambda c: zone.tile_distance(creature.tile, c.tile), reverse=True
        )
        if not creatures:
            return False

        # Build a queue of tiles to run away from c
        c = creatures[0]
        if zone.tile_distance(creature.tile, c.tile) > self.distance_threshold:
            return False

        choices = []
        x,y = creature.tile
        cx, cy = c.tile
        if cx > x:
            choices += (-1,0), (-1,-1), (-1,1)
        elif cx < x:
            choices += (1,0), (1,-1), (1,1)

        if cy > y:
            choices += (0,-1), (-1,-1), (1,-1)
        elif cy < y:
            choices += (0,1), (-1,1), (1,1)

        # dedupe and get list of valid tiles
        choices = list(dict.fromkeys(choices))
        tiles = []
        for c in choices:
            dx,dy = c
            tile = (x+dx,y+dy)
            if zone.can_walk_tile(*tile):
                tiles.append(tile)

        if not tiles:
            return False

        tile = random.choice(tiles)
        creature.queue_movement([tile])
        return True
