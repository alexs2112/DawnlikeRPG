import pygame
import math
import numpy as np
from src.main.constants import *
from src.screens.zoneScreen import ZoneScreen
from src.creatures.turnQueue import TurnQueue

class CombatScreen(ZoneScreen):
    def __init__(self, canvas, player, zone):
        super().__init__(canvas, player, zone)
        self.movements = {}
        creatures = self.arrange_creatures()
        self.turn_queue = TurnQueue(creatures)
        self.current = self.turn_queue.next()

    def arrange_creatures(self):
        # Place each creature from their current absolute position onto the tile they are nearest to
        creatures = self.zone.get_creatures()
        for c in creatures:
            t = c.tile_at_center()
            self.move_creature_to_tile(c, t)
        return creatures

    def move_creature_to_tile(self, c, t):
        tx, ty = t
        dx = tx * TILE_SIZE
        dy = ty * TILE_SIZE

        # Absolute distance between creature and target tile
        dist = math.dist((c.x, c.y), (dx, dy))
        num_points = math.ceil(dist / MOVEMENT_SPEED)
        x_points = np.linspace(c.x, dx, num_points)
        y_points = np.linspace(c.y, dy, num_points)
        points = list(zip(x_points, y_points))

        # Make sure this path exists and does not path into a wall
        move_success = c.move_tile(t, self.zone)
        if move_success and points:
            self.movements[c] = points
            return True
        else:
            return False

    # This will need to be refactored when we implement mouse controls and pathfinding
    def bump(self, c, t):
        # If creature in space, attack them
        other = self.zone.creature_at_tile(t)
        if other:
            c.attack(other)
            if other.hp <= 0:
                self.zone.remove_creature(other)
                self.turn_queue.remove(other)
            return True

        # Else, try to move
        return self.move_creature_to_tile(c,t)

    def handle(self, events):
        for event in events:
            if event.type == pygame.KEYDOWN:

                # Temp
                if event.key == pygame.K_ESCAPE:
                    return None
                elif event.key == pygame.K_SPACE:
                    from src.screens.exploreScreen import ExploreScreen
                    return ExploreScreen(self.canvas, self.player, self.zone)

                # If we control the creature (currently: Always)
                elif event.key == pygame.K_RETURN:
                    self.current = self.turn_queue.next()
                elif event.key == pygame.K_LEFT:
                    new_t = (self.current.tile[0] - 1, self.current.tile[1])
                    self.bump(self.current, new_t)
                elif event.key == pygame.K_RIGHT:
                    new_t = (self.current.tile[0] + 1, self.current.tile[1])
                    self.bump(self.current, new_t)
                elif event.key == pygame.K_UP:
                    new_t = (self.current.tile[0], self.current.tile[1] - 1)
                    self.bump(self.current, new_t)
                elif event.key == pygame.K_DOWN:
                    new_t = (self.current.tile[0], self.current.tile[1] + 1)
                    self.bump(self.current, new_t)
        return self

    def display(self):
        super().display()
        self.draw_queue()

    def draw_creatures(self):
        creatures = self.zone.get_creatures()
        for c in creatures:
            if c in self.movements:
                nx, ny = self.movements[c].pop(0)
                c.x = nx
                c.y = ny
                if not self.movements[c]:
                    self.movements.pop(c, None)
            self.canvas.blit(c.get_sprite(), (c.x, c.y))

    def draw_queue(self):
        x = 10 * TILE_SIZE + 16
        y = 16
        fontSize = 48
        self.write("Turn Order:", fontSize, (x,y))
        y += fontSize
        self.write(self.current.name, fontSize, (x,y), GREEN)

        for c in self.turn_queue.queue:
            y += fontSize
            self.write(c.name, fontSize, (x,y), LIGHTGRAY)
