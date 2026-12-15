import os
import pygame
from src.main.constants import *

FONT_PATH = "BoldPixels.ttf"

class Screen:
    def __init__(self, canvas):
        self.canvas = canvas
        self.load_resources()

        # Cache loading fonts by size
        self.fonts = {}

    def load_resources(self):
        pass

    def handle(self, events):
        pass

    def display(self):
        self.canvas.fill(BLACK)

    def write(self, text, size, pos, colour=(255,255,255)):
        if size not in self.fonts:
            font = pygame.font.Font(os.path.join("resources", "fonts", FONT_PATH), size)
        else:
            font = self.fonts[size]
        text = font.render(text, False, colour)
        self.canvas.blit(text, pos)        
