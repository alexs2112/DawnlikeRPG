import math
import pygame
import numpy as np
from src.main.constants import *
from src.main.camera import Camera
from src.screens.screen import Screen
from src.creatures.pathfinding import find_path

class ZoneScreen(Screen):
    def __init__(self, canvas, player, zone):
        super().__init__(canvas)
        self.player = player
        self.zone = zone
        self.camera = Camera(zone, SCREEN_WIDTH, SCREEN_HEIGHT)

    def display(self):
        super().display()

        self.camera.set_center((self.player.x, self.player.y))
        self.camera.update()
        view = self.camera.get_scaled()
        self.canvas.blit(view, (0,0))

    def move_creature_to_tile(self, c, t):
        tx, ty = t
        dx = tx * TILE_SIZE
        dy = ty * TILE_SIZE

        # Absolute distance between creature and target tile
        dist = math.dist((c.x, c.y), (dx, dy))
        num_points = math.ceil(dist / MOVEMENT_SPEED)
        x_points = map(int, np.linspace(c.x, dx, num_points))
        y_points = map(int, np.linspace(c.y, dy, num_points))
        points = list(zip(x_points, y_points))

        # Make sure this path exists and does not path into a wall
        move_success = c.move_tile(t, self.zone)
        if move_success and points:
            return points
        else:
            return []

    def pathfind_to_mouse(self, creature):
        mouse_tile = self.camera.get_mouse_tile(*pygame.mouse.get_pos())
        return find_path(self.zone, creature.tile, mouse_tile)
