import pygame
from src.main.constants import *
from src.creatures.creature import Alignment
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
                id, filename = self.zone.get_tile(x,y)
                sprite = self.tile_handler.get(filename, id)
                self.surface.blit(sprite, (x * TILE_SIZE - self.pos[0], y * TILE_SIZE - self.pos[1]))

        for c in self.zone.get_creatures():
            self.surface.blit(c.get_sprite(), (c.x - self.pos[0], c.y - self.pos[1]))

    def get_scaled(self):
        return pygame.transform.scale(self.surface, (self.scaled_width, self.scaled_height))

    def set_center(self, pos):
        x = max(min(self.max_width-self.width, pos[0] - self.width // 2), 0)
        y = max(min(self.max_height-self.height, pos[1] - self.height // 2), 0)
        self.pos = (x,y)

    def get_pos(self, sx, sy):
        x = (sx - self.pos[0]) * TILE_SCALE
        y = (sy - self.pos[1]) * TILE_SCALE
        return x, y

    def get_mouse_pos(self, mx, my):
        x = (mx // TILE_SCALE + self.pos[0])
        y = (my // TILE_SCALE + self.pos[1])
        return x, y

    def get_mouse_tile(self, mx, my):
        x = (mx // TILE_SCALE + self.pos[0]) // TILE_SIZE
        y = (my // TILE_SCALE + self.pos[1]) // TILE_SIZE
        return x, y

    def get_tile_pos(self, tx, ty):
        x = (tx * TILE_SIZE - self.pos[0]) * TILE_SCALE
        y = (ty * TILE_SIZE - self.pos[1]) * TILE_SCALE
        return x, y

    def get_mouse_creature(self):
        pos = self.get_mouse_pos(*pygame.mouse.get_pos())
        return self.zone.creature_at_pos(pos)

    def highlight_mouse_creature(self, canvas, colour=None):
        c = self.get_mouse_creature()
        if not c:
            return
        if not colour:
            if c.alignment == Alignment.PLAYER:
                colour = GREEN
            elif c.alignment == Alignment.ENEMY:
                colour = RED
            else:
                colour = CYAN

        highlight = self.get_highlight(c.get_sprite(), colour)
        highlight = pygame.transform.scale(highlight, (highlight.get_width() * TILE_SCALE, highlight.get_height() * TILE_SCALE))
        x, y = self.get_pos(c.x, c.y)
        canvas.blit(highlight, (x,y))

    def get_highlight(self, sprite, colour):
        w,h = sprite.get_size()
        padded = pygame.Surface((w,h), pygame.SRCALPHA)
        padded.blit(sprite)

        mask = pygame.mask.from_surface(padded)
        outline = mask.outline()
        outline_surface = pygame.Surface((w,h), pygame.SRCALPHA)

        for x, y in outline:
            outline_surface.set_at((x, y), colour)
        return outline_surface
