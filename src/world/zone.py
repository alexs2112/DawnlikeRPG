from src.main.constants import *
from src.creatures.creatureFactory import get_creature_factory

class Zone:
    def __init__(self, width, height):
        self.width = width
        self.height = height
        
        self.walls = []
        self.tiles = []     # List of tuples of sprite coordinates

        self.player = None
        self.creatures = [] # List of all non-player creatures

    def get_creatures(self):
        return [self.player] + self.creatures

    # Temporary, we want to eventually load these from pre-build files
    def generate_zone(self):
        for x in range(self.width):
            column = []
            column_walls = []
            for y in range(self.height):
                tile = (3,0)
                if x == 0 or x == self.width-1:
                    wall = True
                    tile = (0,1)
                elif y == 0 or y == self.height-1:
                    wall = True
                    tile = (1,0)
                else:
                    wall = False
                    tile = (5,0)

                # Corners
                if x == 0 and y == 0:
                    tile = (0,0)
                elif x == 0 and y == self.height-1:
                    tile = (0,2)
                elif x == self.width-1 and y == 0:
                    tile = (2,0)
                elif x == self.width-1 and y == self.height-1:
                    tile = (2,2)

                column.append(tile)
                column_walls.append(wall)
            self.tiles.append(column)
            self.walls.append(column_walls)

        self.creatureFactory = get_creature_factory()
        self.add_creature(self.creatureFactory.enemy(), self.width-3, self.height-3)

    def wall_by_pos(self, px, py):
        x = int(px / TILE_SIZE)
        y = int(py / TILE_SIZE)
        if x >= len(self.walls) or y >= len(self.walls[0]) or x < 0 or y < 0:
            return True
        return self.walls[x][y]

    def can_walk_pos(self, px, py):
        if self.wall_by_pos(px, py):
            return False
        for c in self.get_creatures():
            if px >= c.x and px < c.x + TILE_SIZE and py >= c.y and py < c.y + TILE_SIZE:
                return False
        return True

    def can_walk_tile(self, tx, ty):
        if self.walls[tx][ty]:
            return False
        if self.creature_at_tile((tx,ty)):
            return False
        return True

    def creature_at_tile(self, tile):
        for c in self.get_creatures():
            if c.tile == tile:
                return c
        return None

    def add_creature(self, creature, tx, ty):
        self.creatures.append(creature)
        creature.tile = (tx, ty)
        creature.x = tx * TILE_SIZE
        creature.y = ty * TILE_SIZE

    def remove_creature(self, creature):
        # TODO: This crashes if the player dies lol
        self.creatures.remove(creature)
