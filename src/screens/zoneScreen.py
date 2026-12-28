import math
import numpy as np
from src.main.constants import *
from src.main.camera import Camera
from src.screens.screen import Screen
from src.creatures.pathfinding import find_path
from src.main.messages import get_messages

class ZoneScreen(Screen):
    def __init__(self, canvas, player, zone):
        super().__init__(canvas)
        self.player = player
        self.zone = zone
        self.camera = Camera(zone, SCREEN_WIDTH, SCREEN_HEIGHT)
        self.messages = get_messages()

    def display(self):
        super().display()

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

    def update_camera(self, creature):
        self.camera.set_center((creature.x, creature.y))
        self.camera.update()
        view = self.camera.get_scaled()
        self.canvas.blit(view, (0,0))

        self.write_recent_messages(64, SCREEN_HEIGHT-48)

    def pathfind_to_tile(self, creature, tile):
        # Slightly nicer wrapper
        return find_path(self.zone, creature.tile, tile)

    def draw_movement_path(self, path, max=-1):
        for i in range(len(path)):
            tile = path[i]
            px, py = self.camera.get_tile_pos(*tile)
            if max > -1:
                if i >= max:
                    sprite = (16+10,0,5,5)  # RED
                elif i == len(path) - 1:
                    sprite = (16+5,0,5,5)   # GREEN
                else:
                    sprite = (16,0,5,5)     # BLUE
            else:
                sprite = (16,0,5,5)         # BLUE
                if i == len(path) - 1:
                    sprite = (16+5,0,5,5)   # GREEN

            sprite_size = TILE_SIZE*TILE_SCALE*0.3
            offset = TILE_SIZE * TILE_SCALE / 2 - sprite_size / 2
            self.draw("gui.png", sprite, (px+offset,py+offset), (sprite_size, sprite_size))

    def write_recent_messages(self, x, y):
        for msg in self.messages.get_recent():
            self.write(msg, 38, (x,y), WHITE)
            y -= 38
