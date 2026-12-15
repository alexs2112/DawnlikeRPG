import pygame
from enum import Enum
from src.main.constants import *

class State(Enum):
    IDLE = 0

class Alignment(Enum):
    ENEMY = 0       # Will harm you
    NEUTRAL = 1     # Will not harm nor help you
    FRIEND = 2      # Will help you
    PLAYER = -1     # Is controlled by you

class Creature:
    def __init__(self, name, sprite):
        self.name = name
        self.sprite = sprite
        self.state = State.IDLE
        self.alignment = Alignment.ENEMY
        self.x = 0
        self.y = 0
        self.tile = (-1, -1)    # Coordinates of the tile this creature occupies during combat
        self.facing = 0         # 0: Left, 1: Right

    def get_sprite(self):
        if self.facing:
            return pygame.transform.flip(self.sprite.get(), True, False)
        else:
            return self.sprite.get()

    def move(self, dx, dy, zone):
        # Check pos
        cx = self.x + dx
        cy = self.y + dy

        if dx < 0:
            cx += 1
            self.facing = 0
        elif dx > 0:
            cx += TILE_SIZE - 1 # Account for own sprite size when moving right
            self.facing = 1
        if dy > 0:
            cy += TILE_SIZE  - 1# Account for own sprite size when moving down
        elif dy < 0:
            cy += 1

        if zone.wall_by_pos(cx, cy):
            return False
        else:
            self.x += dx
            self.y += dy
            return True

    def move_tile(self, tile, zone):
        if tile[0] > self.tile[0]:
            self.facing = 1
        elif tile[0] < self.tile[0]:
            self.facing = 0

        if zone.walls[tile[0]][tile[1]]:
            return False
        else:
            self.tile = tile
            return True

    def tile_at_center(self):
        cx = self.x + TILE_SIZE / 2 - 1
        cy = self.y + TILE_SIZE / 2 - 1
        return int(cx / TILE_SIZE), int(cy / TILE_SIZE)
