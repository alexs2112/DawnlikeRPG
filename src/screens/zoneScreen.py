from src.main.constants import *
from src.screens.screen import Screen
from src.sprites.tileHandler import get_tile_handler

class ZoneScreen(Screen):
    def __init__(self, canvas, player, zone):
        super().__init__(canvas)
        self.tile_handler = get_tile_handler()
        self.player = player
        self.zone = zone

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
        self.draw_creatures()

    def draw_creatures(self):
        for c in self.get_creatures():
            self.canvas.blit(c.get_sprite(), (c.x, c.y))

    def get_creatures(self):
        return self.zone.creatures + [self.player]
