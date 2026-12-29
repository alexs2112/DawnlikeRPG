import os
import xml.etree.ElementTree as ET
from src.creatures.creatureData import CreatureData

class ZoneLoader:
    def __init__(self, filename):
        self.filename = filename
        self.filepath = os.path.join("resources", "maps", filename)

        self.width = 0
        self.height = 0
        self.tiles = []     # List of ids of tiles (relative to filename)
        self.files = []     # List of filename per tile
        self.creatures = [] # List of creatures by name

    def load(self):
        with open(self.filepath, "r", encoding="UTF-8") as file:
            content = file.read()
            map = ET.fromstring(content)
            self.width = int(map.get("width"))
            self.height = int(map.get("height"))

            # Currently should only be one layer
            for layer in map.findall("layer"):
                data = layer.find("data").text
                tile_ids = [int(tile) for tile in data.split(",") if tile.strip()]

            tile_files = []
            for tileset in map.findall("tileset"):
                firstgid = int(tileset.get("firstgid"))
                source = self.get_png_from_tsx(tileset.get("source"))
                tile_files.append((firstgid, source))

            for base_id in tile_ids:
                id, file = self.relative_tile(base_id, tile_files)
                self.tiles.append(id)
                self.files.append(file)

            # Currently do not have a reason to not flatten objects
            for object in map.findall("objectgroup/object"):
                if object.get("type") == "Creature":

                    # For now, only do active creatures
                    creature = None
                    pos = (-1,-1)
                    is_active = True
                    for prop in object.findall("properties/property"):
                        if prop.get("name") == "creature":
                            creature = prop.get("value")
                        elif prop.get("name") == "isActive":
                            is_active = prop.get("value") == "true"
                    pos = (float(object.get("x")), float(object.get("y")))

                    self.creatures.append(CreatureData(creature, pos, is_active))

    def get_png_from_tsx(self, source):
        # Tileset source is relative to map file
        path = os.path.join(os.path.dirname(self.filepath), source)
        with open(path, "r", encoding="UTF-8") as file:
            content = file.read()
            tileset = ET.fromstring(content)
            filename = tileset.find("image").get("source")
        return filename

    def relative_tile(self, gid, tile_files):
        current_file = None
        current_gid = None

        for first_gid, filename in tile_files:
            if gid < first_gid:
                break

            current_file = filename
            current_gid = first_gid

        if current_file is None:
            return None, None

        return gid - current_gid, current_file

    def get_tile(self, x, y):
        index = int(y * self.width + x)
        return self.tiles[index], self.files[index]
