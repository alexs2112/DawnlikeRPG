from src.main.constants import *
from src.main.camera import Camera
from src.screens.screen import Screen

class ZoneScreen(Screen):
    def __init__(self, canvas, player, zone):
        super().__init__(canvas)
        self.player = player
        self.zone = zone
        self.camera = Camera(zone, SCREEN_WIDTH, SCREEN_HEIGHT)

    def display(self):
        super().display()

        self.camera.set_center((self.player.x, self.player.y))
        self.camera.update()
        view = self.camera.get_scaled()
        self.canvas.blit(view, (0,0))
