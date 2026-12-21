import pygame
import os
from src.main.constants import *

FILES = ["floor.png", "wall.png"]

_tile_handler = None
def get_tile_handler():
    global _tile_handler
    if not _tile_handler:
        _tile_handler = TileHandler()
    return _tile_handler

# Load all tiles into memory, stored by filename and coordinates
class TileHandler:
    def __init__(self):
        self.tiles = {}
        self.load_tiles()

    def load_tiles(self):
        for file in FILES:
            image = pygame.image.load(os.path.join("resources", "tilesets", file))
            w = int(image.get_width() / TILE_SIZE)
            h = int(image.get_height() / TILE_SIZE)
            tiles = []
            for y in range(h):
                for x in range(w):
                    tile = image.subsurface(x*16, y*16, 16, 16)
                    tiles.append(tile)
            self.tiles[file] = tiles

        # Add a null tile if we cannot load it for some reason
        image = pygame.image.load(os.path.join("resources", "gui.png"))
        tile = image.subsurface(0, 0, 16, 16)
        self.tiles["null"] = tile

    def get(self, filename, id):
        if filename not in self.tiles:
            return self.tiles["null"]
        if id >= len(self.tiles[filename]):
            return self.tiles["null"]
        return self.tiles[filename][id]
