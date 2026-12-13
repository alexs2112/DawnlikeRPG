import pygame

class Sprite():
    def __init__(self, spriteList, frameMS):
        self.spriteList = spriteList
        self.frameMS = frameMS

    def get(self):
        ticks = pygame.time.get_ticks()
        return self.spriteList[int((ticks / self.frameMS) % len(self.spriteList))]
