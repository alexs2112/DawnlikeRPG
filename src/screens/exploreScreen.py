import pygame
from src.main.constants import *
from src.screens.screen import Screen
from src.sprites.spriteHandler import SpriteHandler

FILENAME = "character.png"
WIDTH = 16
HEIGHT = 16
IDLE_START = 0
IDLE_FRAMES = 2


class ExploreScreen(Screen):
    def __init__(self, canvas):
        super().__init__(canvas)

        # Load temp sprite
        spriteHandler = SpriteHandler()
        self.sprite = spriteHandler.loadSprite(FILENAME, WIDTH, HEIGHT, IDLE_START, IDLE_FRAMES)

        self.x = SCREEN_WIDTH / 2
        self.y = SCREEN_HEIGHT / 2

    def handle(self, events):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_DOWN]:
            self.y += 8
        if keys[pygame.K_UP]:
            self.y -= 8
        if keys[pygame.K_LEFT]:
            self.x -= 8
        if keys[pygame.K_RIGHT]:
            self.x += 8
        return self

    def display(self):
        super().display()
        self.canvas.blit(self.sprite.get(), (self.x,self.y))
