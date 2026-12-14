import pygame
from src.main.constants import *
from src.screens.screen import Screen
from src.sprites.spriteHandler import SpriteHandler
from src.sprites.tileHandler import TileHandler, get_tile_handler
from src.world.zone import Zone

WIDTH = 16
HEIGHT = 16
IDLE_START = 0
IDLE_FRAMES = 2


class ExploreScreen(Screen):
    def __init__(self, canvas):
        super().__init__(canvas)

        # Load temp sprite
        spriteHandler = SpriteHandler()
        self.sprite = spriteHandler.load_sprite("character.png", WIDTH, HEIGHT, IDLE_START, IDLE_FRAMES)

        self.x = SCREEN_WIDTH / 2
        self.y = SCREEN_HEIGHT / 2

        # Load temp area
        self.zone = Zone(13, 8)
        self.zone.generate_zone()

        self.tile_handler = get_tile_handler()

    def handle(self, events):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_DOWN]:
            self.y += MOVEMENT_SPEED
        if keys[pygame.K_UP]:
            self.y -= MOVEMENT_SPEED
        if keys[pygame.K_LEFT]:
            self.x -= MOVEMENT_SPEED
        if keys[pygame.K_RIGHT]:
            self.x += MOVEMENT_SPEED
        return self

    def display(self):
        super().display()

        for x in range(self.zone.width):
            for y in range(self.zone.height):
                tile = self.zone.tiles[x][y]
                wall = self.zone.walls[x][y]

                if wall:
                    filename = "wall.png"
                else:
                    filename = "floor.png"
                sprite = self.tile_handler.get(filename, tile[0], tile[1])
                self.canvas.blit(sprite, (x*TILE_SIZE, y*TILE_SIZE))

        self.canvas.blit(self.sprite.get(), (self.x,self.y))

    def draw_zone(self):
        for column in self.zone.tiles:
            for (x, y) in column:
                pass
