import pygame

BLACK = (0,0,0)

class Screen:
    def __init__(self, canvas):
        self.canvas = canvas
        self.load_resources()

    def load_resources(self):
        pass

    def handle(self, events):
        pass

    def display(self):
        self.canvas.fill(BLACK)
