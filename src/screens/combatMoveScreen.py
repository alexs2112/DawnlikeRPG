import pygame
from src.main.constants import *
from src.creatures.creature import Stat
from src.screens.zoneScreen import ZoneScreen

class CombatMoveScreen(ZoneScreen):
    def __init__(self, combat_screen):
        super().__init__(combat_screen.canvas, combat_screen.player, combat_screen.zone)
        self.combat_screen = combat_screen
        self.current = self.combat_screen.current
        self.mouse_tile = (-1,-1)
        self.path = []

    def update(self):
        self.mouse_tile = self.camera.get_mouse_tile(*pygame.mouse.get_pos())
        self.path = self.pathfind_to_tile(self.current, self.mouse_tile)[1:]

    def handle(self, events):
        for event in events:
            if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                return self.combat_screen
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 3:
                    return self.combat_screen
                elif event.button == 1:
                    path = self.path[:self.get_max_path_length()]
                    if path:
                        self.combat_screen.add_movement_path(self.current, path)
                        self.current.ap, self.current.movement_left = self.remaining_after_path(path)
                        return self.combat_screen
        return self

    def display(self):
        super().display()
        self.combat_screen.display()

        # TODO: Draw remaining AP/Movement if you were to click at a spot
        # This cannot be done until we rework the UI for combat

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

        # Temp
        self.write("Moving", 48, (0,0))

    def get_max_path_length(self):
        return self.current.ap * self.current.get(Stat.MOVEMENT) + self.current.movement_left

    def remaining_after_path(self, path):
        remaining = self.get_max_path_length() - len(path)
        ap_left = int(remaining / self.current.get(Stat.MOVEMENT))
        movement_left = int(remaining % self.current.get(Stat.MOVEMENT))
        return ap_left, movement_left
        
