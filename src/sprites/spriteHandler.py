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

    def load_sprite(self, sx, sy, width=16, height=16, frames=2, filename="character.png"):
        image = pygame.image.load(os.path.join("resources", filename))
        spriteList = []
        for i in range(frames):
            subsurface = image.subsurface(sx + width*i, sy, width, height)
            scaled = pygame.transform.scale(subsurface, (TILE_SIZE, TILE_SIZE))
            spriteList.append(scaled)
        return Sprite(spriteList, 500)
