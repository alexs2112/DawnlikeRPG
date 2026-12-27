import pygame

from src.main.constants import *
from src.screens.zoneScreen import ZoneScreen
from src.creatures.turnQueue import TurnQueue
from src.creatures.creature import Stat

class CombatScreen(ZoneScreen):
    def __init__(self, canvas, player, zone):
        super().__init__(canvas, player, zone)
        self.movements = {}     # Frame-by-frame moves between tiles
        self.move_tiles = {}    # List of remaining tiles for a full move
        self.mouse_tile = (-1,-1)
        self.path = []          # Path to the current mouse_tile

        creatures = self.arrange_creatures()
        self.turn_queue = TurnQueue(creatures)
        self.current = self.turn_queue.next()

    def update(self):
        self.update_movements()

        self.mouse_tile = self.camera.get_mouse_tile(*pygame.mouse.get_pos())
        self.path = self.pathfind_to_tile(self.current, self.mouse_tile)[1:]

    def handle(self, events):
        for event in events:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:    # Temp
                    return None
                elif event.key == pygame.K_SPACE:   # Temp
                    from src.screens.exploreScreen import ExploreScreen
                    return ExploreScreen(self.canvas, self.player, self.zone)

                elif event.key == pygame.K_RETURN:
                    self.current = self.turn_queue.next()
                    self.current.ap = self.current.get(Stat.MAX_AP)

            elif event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:
                    path = self.path[:self.get_max_path_length()]
                    if path:
                        self.move_tiles[self.current] = path
                        self.current.ap, self.current.movement_left = self.remaining_after_path(path)

        if len(self.zone.creatures) == 0:
            from src.screens.exploreScreen import ExploreScreen
            return ExploreScreen(self.canvas, self.player, self.zone)

        return self

    def display(self):
        super().display()

        # TODO: Somewhat duplicated code between this and exploreScreen
        max_len = self.get_max_path_length()
        for i in range(len(self.path)):
            tile = self.path[i]
            px, py = self.camera.get_tile_pos(*tile)
            if i < max_len:
                sprite = (16,0,5,5)
                if i == len(self.path) - 1:
                    sprite = (16+5,0,5,5)
            else:
                sprite = (16+10,0,5,5)

            sprite_size = TILE_SIZE*TILE_SCALE*0.3
            offset = TILE_SIZE * TILE_SCALE / 2 - sprite_size / 2
            self.draw("gui.png", sprite, (px+offset,py+offset), (sprite_size, sprite_size))

        # Right Side:
        x = 10 * TILE_SIZE * TILE_SCALE + 16
        y = 16
        x,y = self.draw_current_stats(x,y)
        self.draw_queue(x,y)

    def arrange_creatures(self):
        # Place each creature from their current absolute position onto the tile they are nearest to
        creatures = self.zone.get_creatures()
        for c in creatures:
            t = c.tile_at_center()
            points = self.move_creature_to_tile(c, t)
            if points:
                self.movements[c] = points
        return creatures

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
        points = self.move_creature_to_tile(c,t)
        if points:
            self.movements[c] = points
        return len(points) > 0

    def draw_current_stats(self, x, y):
        fontSize = 48
        self.write(self.current.name, fontSize, (x,y))
        y += fontSize

        for i in range(self.current.get(Stat.MAX_AP)):
            if i < self.current.ap:
                self.draw("gui.png", (0,16), (x + i*48, y), (fontSize,fontSize))
            else:
                self.draw("gui.png", (16,16), (x + i*48, y), (fontSize,fontSize))
        self.write(f"MOVE: {self.current.movement_left}", 32, (x + self.current.get(Stat.MAX_AP) * 48 + 16, y + 8))
        y += fontSize + 16
        return x, y

    def draw_queue(self, x, y):
        fontSize = 48
        self.write("Turn Order:", fontSize, (x,y))
        y += fontSize
        self.write(self.current.name, fontSize, (x,y), GREEN)

        for c in self.turn_queue.queue:
            y += fontSize
            self.write(c.name, fontSize, (x,y), LIGHTGRAY)
        return x, y + fontSize

    def update_movements(self):
        creatures = self.zone.get_creatures()
        for c in creatures:
            if c in self.movements:
                c.x, c.y = self.movements[c].pop(0)
                if not self.movements[c]:
                    self.movements.pop(c, None)

            if c not in self.movements:
                if c in self.move_tiles:
                    self.movements[c] = self.move_creature_to_tile(c, self.move_tiles[c].pop(0))
                    if not self.move_tiles[c]:
                        self.move_tiles.pop(c, None)

    def get_max_path_length(self):
        return self.current.ap * self.current.get(Stat.MOVEMENT) + self.current.movement_left

    def remaining_after_path(self, path):
        remaining = self.get_max_path_length() - len(path)
        ap_left = int(remaining / self.current.get(Stat.MOVEMENT))
        movement_left = int(remaining % self.current.get(Stat.MOVEMENT))
        return ap_left, movement_left
