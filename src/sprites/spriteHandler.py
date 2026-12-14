import pygame
import os
from src.main.constants import *
from src.sprites.sprite import Sprite

_sprite_handler = None
def get_sprite_handler():
    global _sprite_handler
    if not _sprite_handler:
        _sprite_handler = SpriteHandler()
    return _sprite_handler

class SpriteHandler:
    def __init__(self):
        pass

    def load_sprite(self, filename, width, height, start, frames):
        image = pygame.image.load(os.path.join("resources", filename))
        spriteList = []
        for i in range(frames):
            subsurface = image.subsurface(start + width*i, 0, width, height)
            scaled = pygame.transform.scale(subsurface, (TILE_SIZE, TILE_SIZE))
            spriteList.append(scaled)
        return Sprite(spriteList, 500)
