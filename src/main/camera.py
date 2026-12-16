import pygame
from src.main.constants import *
from src.sprites.tileHandler import get_tile_handler

class Camera:
    def __init__(self, zone, width, height):
        self.zone = zone
        self.width = width
        self.height = height
        self.surface = pygame.Surface((int(width / TILE_SCALE), int(height / TILE_SCALE)))
        self.pos = (0,0)
        self.tile_handler = get_tile_handler()

    def update(self):
        self.surface.fill(BLACK)
        for x in range(self.zone.width):
            for y in range(self.zone.height):
                tile = self.zone.tiles[x][y]
                wall = self.zone.walls[x][y]

                if wall:
                    filename = "wall.png"
                else:
                    filename = "floor.png"
                sprite = self.tile_handler.get(filename, tile[0], tile[1])
                self.surface.blit(sprite, (x*TILE_SIZE, y*TILE_SIZE))

        for c in self.zone.get_creatures():
            self.surface.blit(c.get_sprite(), (c.x, c.y))

    def get_scaled(self):
        return pygame.transform.scale(self.surface, (self.width, self.height))
