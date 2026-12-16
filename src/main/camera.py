import pygame
from src.main.constants import *
from src.sprites.tileHandler import get_tile_handler

class Camera:
    def __init__(self, zone, width, height):
        self.zone = zone
        self.scaled_width = width
        self.scaled_height = height
        self.width = width // TILE_SCALE
        self.height = height // TILE_SCALE
        self.max_width = self.zone.width * TILE_SIZE
        self.max_height = self.zone.height * TILE_SIZE
        self.surface = pygame.Surface((self.width, self.height))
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
                self.surface.blit(sprite, (x * TILE_SIZE - self.pos[0], y * TILE_SIZE - self.pos[1]))

        for c in self.zone.get_creatures():
            self.surface.blit(c.get_sprite(), (c.x - self.pos[0], c.y - self.pos[1]))

    def get_scaled(self):
        return pygame.transform.scale(self.surface, (self.scaled_width, self.scaled_height))

    def set_center(self, pos):
        x = max(min(self.max_width-self.width, pos[0] - self.width // 2), 0)
        # x = min(max(0, pos[0] - self.width // 2), self.max_width - self.width)
        # y = pos[1] - self.height // 2
        y = max(min(self.max_height-self.height, pos[1] - self.height // 2), 0)
        self.pos = (x,y)
