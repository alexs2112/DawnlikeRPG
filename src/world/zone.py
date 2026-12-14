class Zone:
    def __init__(self, width, height):
        self.width = width
        self.height = height
        
        self.walls = []     # 0: Floor, 1: Wall
        self.tiles = []     # List of tuples of sprite coordinates

    # Temporary, we want to eventually load these from pre-build files
    def generate_zone(self):
        for x in range(self.width):
            column = []
            column_walls = []
            for y in range(self.height):
                i = 0
                tile = (3,0)
                if x == 0 or x == self.width-1:
                    i = 1
                    tile = (0,1)
                elif y == 0 or y == self.height-1:
                    i = 1
                    tile = (1,0)
                else:
                    # Floor
                    tile = (1,1)

                # Corners
                if x == 0 and y == 0:
                    tile = (0,0)
                elif x == 0 and y == self.height-1:
                    tile = (0,2)
                elif x == self.width-1 and y == 0:
                    tile = (2,0)
                elif x == self.width-1 and y == self.height-1:
                    tile = (2,2)

                column.append(tile)
                column_walls.append(i)
            self.tiles.append(column)
            self.walls.append(column_walls)
