import pygame
from src.main.constants import *
from src.main.controls import *
from src.screens.zoneScreen import ZoneScreen
from src.screens.dialogue.dialogueDisplay import DialogueDisplay
from src.creatures.pathfinding import find_path

WIDTH = 16
HEIGHT = 16
IDLE_START = 0
IDLE_FRAMES = 2

class ExploreScreen(ZoneScreen):
    def __init__(self, canvas, player, zone):
        super().__init__(canvas, player, zone)

        self.dialogue = None
        self.dialogue_pos = (512, SCREEN_HEIGHT - 320)
        self.dialogue_dimensions = (SCREEN_WIDTH - 512 * 2, 320)

        self.player_path = []           # Tiles for the player to follow
        self.player_movement_queue = [] # Steps to the next tile
        self.to_speak = None            # If we are pathing next to a creature to speak to them

    def update(self):
        self.update_player_movement()

        if self.dialogue:
            self.dialogue.update()

    def handle(self, events):
        if self.dialogue:
            for event in events:
                if event.type == pygame.KEYDOWN:
                    if self.dialogue.is_finished():
                        if event.key in NUMBER_KEYS:
                            index = NUMBER_KEYS.index(event.key)
                            self.dialogue.select(index)
                            if self.dialogue.is_done():
                                self.dialogue = None
                    else:
                        self.dialogue.reveal_all()

                elif event.type == pygame.MOUSEBUTTONDOWN:
                    if self.dialogue.is_finished():
                        if event.button == 1:
                            mx, my = pygame.mouse.get_pos()
                            x, y = mx - self.dialogue_pos[0], my - self.dialogue_pos[1]
                            self.dialogue.click((x,y))
                            if self.dialogue.is_done():
                                self.dialogue = None
                    else:
                        self.dialogue.reveal_all()

        else:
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
                        self.dialogue = DialogueDisplay("test.ink.json", self.dialogue_pos, self.dialogue_dimensions)

                elif event.type == pygame.MOUSEBUTTONDOWN :
                    if event.button == 1:
                        self.player.tile = self.zone.tile_by_pos(self.player.x, self.player.y)
                        mouse_tile = self.camera.get_mouse_tile(*pygame.mouse.get_pos())
                        self.player_path = self.pathfind_to_tile(self.player, mouse_tile)

                        mouse_creature = self.camera.get_mouse_creature()
                        if mouse_creature and mouse_creature.dialogue_file:
                            self.to_speak = mouse_creature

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

        if self.dialogue:
            mx, my = pygame.mouse.get_pos()
            x, y = mx - self.dialogue_pos[0], my - self.dialogue_pos[1]
            dialogue_box = self.dialogue.get((x,y))
            self.canvas.blit(dialogue_box, self.dialogue_pos)

    def reset_mouse(self):
        self.player_path = []
        self.player_movement_queue = []
        self.to_speak = None

    def update_player_movement(self):
        if self.player_movement_queue:
            self.player.x, self.player.y = self.player_movement_queue.pop(0)

        if not self.player_movement_queue:
            if self.player_path:
                self.player_movement_queue = self.move_creature_to_tile(self.player, self.player_path.pop(0))

        if not self.player_movement_queue and not self.player_path and self.to_speak:
            self.dialogue = DialogueDisplay(self.to_speak.dialogue_file, self.dialogue_pos, self.dialogue_dimensions)
            self.to_speak = None
