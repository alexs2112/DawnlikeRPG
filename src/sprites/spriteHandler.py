import pygame
import os
from src.sprites.sprite import Sprite

class SpriteHandler:
    def __init__(self):
        pass

    def loadSprite(self, filename, width, height, start, frames):
        image = pygame.image.load(os.path.join("resources", filename))
        spriteList = []
        for i in range(frames):
            spriteList.append(image.subsurface(start + width*i, 0, width, height))
        return Sprite(spriteList, 500)
