import pygame
from src.main.constants import *
from src.screens.zoneScreen import ZoneScreen

WIDTH = 16
HEIGHT = 16
IDLE_START = 0
IDLE_FRAMES = 2


class ExploreScreen(ZoneScreen):
    def __init__(self, canvas, player, zone):
        super().__init__(canvas, player, zone)

        self.clicked_tile = (-1,-1)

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
            if event.type == pygame.KEYDOWN:
                self.clicked_tile = (-1,-1)
                if event.key == pygame.K_ESCAPE:
                    return None
                elif event.key == pygame.K_SPACE:
                    # TEMP: Testing
                    from src.screens.combatScreen import CombatScreen
                    return CombatScreen(self.canvas, self.player, self.zone)

            elif event.type == pygame.MOUSEBUTTONDOWN :
                self.clicked_tile = (-1,-1)
                if event.button == 3:
                    self.clicked_tile = self.camera.get_mouse_tile(*pygame.mouse.get_pos())

        if self.zone.combat_check():
            self.clicked_tile = (-1,-1)
            from src.screens.combatScreen import CombatScreen
            return CombatScreen(self.canvas, self.player, self.zone)
        
        return self

    def display(self):
        super().display()
        px, py = self.camera.get_tile_pos(*self.clicked_tile)
        pygame.draw.rect(self.canvas, (0,255,0), (px,py,TILE_SIZE*TILE_SCALE, TILE_SIZE*TILE_SCALE))
        
