import os
import pygame
from src.main.constants import *
from src.main.textHandler import get_text_handler

class Screen:
    def __init__(self, canvas):
        self.canvas = canvas
        self.text_handler = get_text_handler()

        # Cache loaded UI elements by filename and rect (formatted as a string)
        self.cache = {}

    # 1. Triggers once per frame
    def update(self):
        pass

    # 2. Handle player events, checks for events once per frame
    def handle(self, events):
        pass

    # 3. Triggers once per frame to update the canvas
    def display(self):
        self.canvas.fill(BLACK)

    def draw(self, filename, src, dest, dimensions, new_surface=None):
        # src: (x,y) or (x,y,w,h)
        # dest: (pos_x, pos_y)
        # dimensions: (width, height)
        if len(src) == 4:
            x,y,w,h = src
        else:
            x,y = src
            w = 16
            h = 16
        name = f"{filename}-{x}-{y}-{w}-{h}"
        if name in self.cache:
            subsurface = self.cache[name]
        else:
            image = pygame.image.load(os.path.join("resources", filename))
            subsurface = image.subsurface(x,y,w,h)
            self.cache[name] = subsurface
        scaled = pygame.transform.scale(subsurface, dimensions)

        if not new_surface:
            new_surface = self.canvas
        new_surface.blit(scaled, dest)

    def write(self, text, size, pos, colour=(255,255,255), new_surface=None):
        if not new_surface:
            new_surface = self.canvas
        return self.text_handler.write(new_surface, text, size, pos, colour)
