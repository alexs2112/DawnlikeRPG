class TargetArea:
    def get_tiles(self, origin):
        pass

class Circle(TargetArea):
    def __init__(self, radius):
        self.radius = radius

    def get_tiles(self, origin):
        tiles = []

        ox, oy = origin

        for x in range(-self.radius, self.radius + 1):
            for y in range(-self.radius, self.radius + 1):
                if x*x + y*y <= self.radius*self.radius:
                    tiles.append((ox + x, oy + y))

        return tiles

class Square(TargetArea):
    def __init__(self, size):
        self.size = size

    def get_tiles(self, origin):
        tiles = []
        offset = self.size // 2

        ox, oy = origin

        for x in range(-offset, offset + 1):
            for y in range(-offset, offset + 1):
                tiles.append((ox + x, oy + y))

        return tiles
