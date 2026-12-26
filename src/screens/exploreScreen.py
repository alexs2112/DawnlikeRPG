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

        self.clicked_tile = (-1,-1)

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
                if event.button == 3:
                    self.player_pathfind()

        # if self.zone.combat_check():
        #     self.reset_mouse()
        #     from src.screens.combatScreen import CombatScreen
        #     return CombatScreen(self.canvas, self.player, self.zone)

        return self

    def display(self):
        super().display()
        px, py = self.camera.get_tile_pos(*self.clicked_tile)

        for i in range(len(self.player_path)):
            tile = self.player_path[i]
            px, py = self.camera.get_tile_pos(*tile)
            sprite = (16,0,5,5)
            if i == len(self.player_path) - 1:
                sprite = (16+5,0,5,5)

            sprite_size = TILE_SIZE*TILE_SCALE*0.3
            offset = TILE_SIZE * TILE_SCALE / 2 - sprite_size / 2
            self.draw("gui.png", sprite, (px+offset,py+offset), (sprite_size, sprite_size))

    def reset_mouse(self):
        self.clicked_tile = (-1,-1)
        self.player_path = []
        self.player_movement_queue = []

    def player_pathfind(self):
        self.player.tile = self.zone.tile_by_pos(self.player.x, self.player.y)
        self.clicked_tile = self.camera.get_mouse_tile(*pygame.mouse.get_pos())
        self.player_path = find_path(self.zone, self.player.tile, self.clicked_tile)

    def update_player_movement(self):
        if self.player_movement_queue:
            self.player.x, self.player.y = self.player_movement_queue.pop(0)

        if not self.player_movement_queue:
            if self.player_path:
                self.player_movement_queue = self.move_creature_to_tile(self.player, self.player_path.pop(0))

        if not (self.player_movement_queue or self.player_path):
            self.clicked_tile = (-1,-1)
