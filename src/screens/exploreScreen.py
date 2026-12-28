import pygame
from src.main.constants import *
from src.screens.zoneScreen import ZoneScreen
from src.creatures.pathfinding import find_path

WIDTH = 16
HEIGHT = 16
IDLE_START = 0
IDLE_FRAMES = 2


class ExploreScreen(ZoneScreen):
    def __init__(self, canvas, player, zone):
        super().__init__(canvas, player, zone)

        self.player_path = []           # Tiles for the player to follow
        self.player_movement_queue = [] # Steps to the next tile

    def update(self):
        self.update_player_movement()

    def handle(self, events):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_DOWN]:
            self.player.move(0, MOVEMENT_SPEED, self.zone)
        if keys[pygame.K_UP]:
            self.player.move(0, -MOVEMENT_SPEED, self.zone)
        if keys[pygame.K_LEFT]:
            self.player.move(-MOVEMENT_SPEED, 0, self.zone)
        if keys[pygame.K_RIGHT]:
            self.player.move(MOVEMENT_SPEED, 0, self.zone)

        for event in events:
            if event.type in [pygame.KEYDOWN, pygame.MOUSEBUTTONDOWN]:
                self.reset_mouse()

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    return None
                elif event.key == pygame.K_SPACE:
                    # TEMP: Testing
                    from src.screens.combatScreen import CombatScreen
                    return CombatScreen(self.canvas, self.player, self.zone)

            elif event.type == pygame.MOUSEBUTTONDOWN :
                if event.button == 1:
                    self.player.tile = self.zone.tile_by_pos(self.player.x, self.player.y)
                    mouse_tile = self.camera.get_mouse_tile(*pygame.mouse.get_pos())
                    self.player_path = self.pathfind_to_tile(self.player, mouse_tile)

        if self.zone.combat_check():
            self.reset_mouse()
            from src.screens.combatScreen import CombatScreen
            return CombatScreen(self.canvas, self.player, self.zone)

        return self

    def display(self):
        super().display()
        self.update_camera(self.player)
        self.draw_movement_path(self.player_path)

        self.camera.highlight_mouse_creature(self.canvas)

    def reset_mouse(self):
        self.player_path = []
        self.player_movement_queue = []

    def update_player_movement(self):
        if self.player_movement_queue:
            self.player.x, self.player.y = self.player_movement_queue.pop(0)

        if not self.player_movement_queue:
            if self.player_path:
                self.player_movement_queue = self.move_creature_to_tile(self.player, self.player_path.pop(0))
