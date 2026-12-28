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
        self.to_attack = None   # Creature to attack at the end of movement
        self.mouse_tile = (-1,-1)
        self.path = []          # Path to the current mouse_tile

        creatures = self.arrange_creatures()
        self.turn_queue = TurnQueue(creatures)
        self.current = self.turn_queue.next()

    def update(self):
        self.update_movements()
        self.update_to_attack()

        self.mouse_tile = self.camera.get_mouse_tile(*pygame.mouse.get_pos())
        self.path = self.pathfind_to_tile(self.current, self.mouse_tile)[1:]

    def handle(self, events):
        if not self.input_allowed():
            return self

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
                    target = self.zone.creature_at_tile(self.mouse_tile)
                    if path:
                        self.move_tiles[self.current] = path
                        self.current.ap, self.current.movement_left = self.remaining_after_path(path)
                        if target:
                            # Queue the target to attack once movement is done
                            # TODO: Account for higher range than 1
                            self.to_attack = target
                    elif target:
                        # Attack if in range
                        if self.can_attack(target):
                            self.attack(target)

        if len(self.zone.creatures) == 0:
            from src.screens.exploreScreen import ExploreScreen
            return ExploreScreen(self.canvas, self.player, self.zone)

        return self

    def display(self):
        super().display()
        self.update_camera(self.current)

        self.draw_paths()
        self.draw_attack_indicator()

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

    def input_allowed(self):
        return not (self.movements or self.move_tiles)

    def can_attack(self, target):
        distance = self.zone.tile_distance(self.current.tile, target.tile)
        if target and distance <= self.current.get(Stat.RANGE) and self.current.ap >= 1:
            return True
        return False

    def attack(self, target):
        self.current.attack(target)
        if target.hp <= 0:
            self.zone.remove_creature(target)
            self.turn_queue.remove(target)
        self.current.ap -= 1

    def draw_current_stats(self, x, y):
        fontSize = 48
        self.write(self.current.name, fontSize, (x,y))
        y += fontSize
        x,y = self.draw_current_ap(x,y)
        return x, y

    def draw_current_ap(self, x, y):
        max_ap = self.current.get(Stat.MAX_AP)

        if self.input_allowed():
            path = self.path[:self.get_max_path_length()]
            rem_ap, rem_move = self.remaining_after_path(path)
            movement = rem_move
        else:
            rem_ap = self.current.ap
            movement = self.current.movement_left

        for i in range(max_ap):
            if i < rem_ap:
                sprite = (0, 16)
            elif i < self.current.ap:
                sprite = (16, 16)
            else:
                sprite = (32, 16)

            self.draw("gui.png", sprite, (x + i * 48, y), (48, 48))

        colour = LIGHTGRAY if self.input_allowed() else WHITE
        self.write(f"MOVE: {movement}", 32, (x + max_ap * 48 + 16, y + 8), colour)
        y += 48 + 16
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

    def update_to_attack(self):
        if self.to_attack and not (self.movements or self.move_tiles):
            if self.can_attack(self.to_attack):
                self.attack(self.to_attack)
            self.to_attack = None

    def get_max_path_length(self):
        return self.current.ap * self.current.get(Stat.MOVEMENT) + self.current.movement_left

    def remaining_after_path(self, path):
        remaining = self.get_max_path_length() - len(path)
        ap_left = int(remaining / self.current.get(Stat.MOVEMENT))
        movement_left = int(remaining % self.current.get(Stat.MOVEMENT))
        return ap_left, movement_left

    def draw_paths(self):
        # If no queued movements, follow the mouse
        if not self.move_tiles:
            max_len = self.get_max_path_length()
            self.draw_movement_path(self.path, max_len)

        # Otherwise, show movements
        for path in self.move_tiles.values():
            self.draw_movement_path(path)

    def draw_attack_indicator(self):
        target = self.zone.creature_at_tile(self.mouse_tile)
        if not target or self.current == target:
            return

        path = self.path[:self.get_max_path_length()]
        rem_ap, _ = self.remaining_after_path(path)

        if rem_ap >= 1:
            self.camera.highlight_mouse_creature(self.canvas, RED)
