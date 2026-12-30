import pygame
from src.main.constants import TILE_SCALE

class Sprite():
    def __init__(self, spriteList, frameMS):
        self.spriteList = spriteList
        self.frameMS = frameMS

    def get(self):
        ticks = pygame.time.get_ticks()
        return self.spriteList[int((ticks / self.frameMS) % len(self.spriteList))]

    def get_scaled(self, scale_factor=TILE_SCALE):
        width = self.get().get_width()
        height = self.get().get_height()
        return pygame.transform.scale(self.get(), (width * scale_factor, height * scale_factor))
