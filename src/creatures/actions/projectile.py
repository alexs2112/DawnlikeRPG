import math
import numpy as np
from src.creatures.actions.action import Action
from src.main.constants import *

# Fire a projectile from start to finish following a linear path
# Trigger a function call once it is done, likely to create another action
class Projectile(Action):
    def __init__(self, caster, projectile_sprite, start_tile, end_tile, ms_per_tile=100):
        self.caster = caster
        self.projectile_sprite = projectile_sprite
        self.func = None        # This triggers once the projectile has reached its destination
        self.x = int(start_tile[0] * TILE_SIZE)
        self.y = int(start_tile[1] * TILE_SIZE)

        # TODO: Process copied from ZoneScreen
        dist = math.dist(start_tile, end_tile) * 2
        num_points = math.ceil(dist)
        x_points = map(int, np.linspace(start_tile[0] * TILE_SIZE, end_tile[0] * TILE_SIZE, num_points))
        y_points = map(int, np.linspace(start_tile[1] * TILE_SIZE, end_tile[1] * TILE_SIZE, num_points))
        self.points = list(zip(x_points, y_points))

        self.frames_per_point = max(1, round(FRAMERATE * (ms_per_tile / 2) / 1000))
        self.max_frames = self.frames_per_point * len(self.points)
        super().__init__(self.max_frames)

    def update(self, zone, creature):
        self.frames -= 1
        current = (self.max_frames - self.frames) // self.frames_per_point
        current = min(current, len(self.points) - 1)
        self.x, self.y = self.points[current]

    def kill(self, zone, creature):
        self.func(zone, creature)

    def set_func(self, func):
        self.func = func

    def get_sprite(self):
        return self.projectile_sprite, (self.x,self.y)
