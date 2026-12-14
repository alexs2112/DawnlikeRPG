from src.main.constants import *
from src.screens.screen import Screen

class ZoneScreen(Screen):
    def __init__(self, canvas, player, zone):
        super().__init__(canvas)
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

        self.canvas.blit(self.player.get_sprite(), (self.player.x, self.player.y))
    