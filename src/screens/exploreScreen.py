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
                if event.key == pygame.K_ESCAPE:
                    return None
                elif event.key == pygame.K_SPACE:
                    # TEMP: Testing
                    from src.screens.combatScreen import CombatScreen
                    return CombatScreen(self.canvas, self.player, self.zone)

        if self.zone.combat_check():
            from src.screens.combatScreen import CombatScreen
            return CombatScreen(self.canvas, self.player, self.zone)
        
        return self

    def display(self):
        super().display()
