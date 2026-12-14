import pygame
from src.main.constants import *

class Creature:
    def __init__(self, name, sprite):
        self.name = name
        self.sprite = sprite
        self.state = "IDLE"
        self.x = 0
        self.y = 0
        self.facing = 0     # 0: Left, 1: Right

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
            return
        else:
            self.x += dx
            self.y += dy
