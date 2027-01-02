import os
import pygame
import string

FONT_PATH = "BoldPixels.ttf"

_text_handler = None
def get_text_handler():
    global _text_handler
    if not _text_handler:
        _text_handler = TextHandler()
    return _text_handler

def get_font(size):
    handler = get_text_handler()
    return handler.get_font(size)

class TextHandler:
    def __init__(self):
        self.fonts = {}

    def get_font(self, size):
        if size not in self.fonts:
            font = pygame.font.Font(os.path.join("resources", "fonts", FONT_PATH), size)
        else:
            font = self.fonts[size]
        return font

    def write(self, surface, text, size, pos, colour=(255,255,255)):
        font = self.get_font(size)
        text = font.render(text, False, colour)
        surface.blit(text, pos)
        return text.get_width(), text.get_height()

    def write_centered(self, surface, text, size, pos, colour=(255,255,255)):
        font = self.get_font(size)
        text = font.render(text, False, colour)
        x,y = pos
        x -= text.get_width() / 2
        surface.blit(text, (x,y))
        return text.get_width(), text.get_height()

    def average_width(self, font_size):
        font = self.get_font(font_size)
        chars = string.ascii_letters + string.digits
        return font.size(chars)[0] / len(chars)
