from src.main.constants import *
from src.world.zoneLoader import ZoneLoader
from src.creatures.creatureFactory import get_creature_factory
from src.creatures.creature import Alignment

WALL_FILE = "wall.png"

class Zone:
    def __init__(self, filename):
        self.data = ZoneLoader(filename)
        self.data.load()
        self.width = self.data.width
        self.height = self.data.height

        self.player = None
        self.creatures = [] # List of all non-player creatures
        self.creature_factory = get_creature_factory()
        self.spawn_creatures()

    def get_creatures(self):
        return [self.player] + self.creatures

    def get_tile(self, tx, ty):
        return self.data.get_tile(tx,ty)

    def is_wall(self, tx, ty):
        _, filename = self.data.get_tile(tx,ty)
        return filename == WALL_FILE

    def tile_by_pos(self, px, py):
        return (int(px/TILE_SIZE), int(py/TILE_SIZE))

    def pos_by_tile(self, px, py):
        return (px * TILE_SIZE, py * TILE_SIZE)

    def wall_by_pos(self, px, py):
        x,y = self.tile_by_pos(px,py)
        if x >= self.width or y >= self.height or x < 0 or y < 0:
            return True
        return self.is_wall(x,y)

    def can_walk_pos(self, px, py):
        if self.wall_by_pos(px, py):
            return False
        for c in self.get_creatures():
            if px >= c.x and px < c.x + TILE_SIZE and py >= c.y and py < c.y + TILE_SIZE:
                return False
        return True

    def can_walk_tile(self, tx, ty):
        if self.is_wall(tx,ty):
            return False
        if self.creature_at_tile((tx,ty)):
            return False
        return True

    def creature_at_tile(self, tile):
        for c in self.get_creatures():
            if c.tile == tile:
                return c
        return None

    def creature_at_pos(self, pos):
        x, y = pos
        for c in self.get_creatures():
            if c.x <= x < c.x + TILE_SIZE and c.y <= y < c.y + TILE_SIZE:
                return c
        return None

    def spawn_creatures(self):
        for data in self.data.creatures:
            c = self.creature_factory.creature_by_name(data.creature)
            tx,ty = self.tile_by_pos(data.pos[0], data.pos[1])
            self.add_creature(c, tx, ty)

    def add_creature(self, creature, tx, ty):
        self.creatures.append(creature)
        creature.tile = (tx, ty)
        creature.x = tx * TILE_SIZE
        creature.y = ty * TILE_SIZE

    def remove_creature(self, creature):
        # TODO: This crashes if the player dies lol
        self.creatures.remove(creature)

    def combat_check(self):
        # If the player is too close to enemies, start combat
        for c in self.creatures:
            if abs(self.player.x - c.x) < TILE_SIZE * 3 and abs(self.player.y - c.x < TILE_SIZE * 3) and c.alignment == Alignment.ENEMY:
                return True
        return False

    def tile_distance(self, t1, t2):
        dx = abs(t1[0] - t2[0])
        dy = abs(t1[1] - t2[1])

        return max(dx, dy)
