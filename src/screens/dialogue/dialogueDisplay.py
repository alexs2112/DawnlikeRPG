import pygame
from src.screens.dialogue.dialogueManager import DialogueManager
from src.main.textHandler import get_text_handler
from src.main.clock import get_clock
from src.main.constants import *

BACKGROUND_COLOUR = (34,32,52)
BORDER_COLOUR = (203,219,252)
TEXT_COLOUR = (155,173,183)
HIGHLIGHT_COLOUR = (255,255,255)
FONT_SIZE = 32

class DialogueDisplay:
    def __init__(self, filename, pos, dimensions):
        self.manager = DialogueManager(filename)
        self.pos = pos
        self.width, self.height = dimensions
        self.canvas = pygame.Surface(dimensions, pygame.SRCALPHA)
        self.text_handler = get_text_handler()

        self.max_chars = self.get_max_chars(self.width)
        self.manager.advance(self.max_chars)

    def update(self):
        ms = get_clock().get_time()
        self.manager.update(ms)

    def get(self, pos):
        self.canvas.fill(BACKGROUND_COLOUR)
        pygame.draw.rect(self.canvas, BORDER_COLOUR, (0, 0, self.width, self.height), width=3)

        y = 32

        title = self.manager.get_tag("title")
        if title:
            self.text_handler.write(self.canvas, title, FONT_SIZE, (32, y), WHITE)
            y += FONT_SIZE + 6

        for i, line in enumerate(self.manager.get_visible()):
            self.text_handler.write(self.canvas, line, FONT_SIZE, (48, y + i * FONT_SIZE), TEXT_COLOUR)

        # Only display choices when text scroll is finished
        if self.manager.finished:
            choice_start = self.get_choice_start()
            pygame.draw.line(self.canvas, TEXT_COLOUR, (32, choice_start - 16), (self.width - 32, choice_start - 16), width=3)

            mouse = self.mouse_option(pos)
            for i, choice in enumerate(self.manager.get_choices()):
                c = TEXT_COLOUR
                if mouse == i:
                    c = HIGHLIGHT_COLOUR
                self.text_handler.write(self.canvas, f"{str(i+1)}: {choice}", FONT_SIZE, (96, choice_start + i * FONT_SIZE), c)
        return self.canvas

    def select(self, index):
        if -1 < index < len(self.manager.get_choices()):
            self.manager.choose(index)
            self.manager.advance(self.max_chars)

    def click(self, pos):
        index = self.mouse_option(pos)
        self.select(index)

    def mouse_option(self, pos):
        _, y = pos
        line_height = self.text_handler.get_font(FONT_SIZE).get_height()
        start_y = self.get_choice_start()

        if start_y <= y < self.height:
            return (y - start_y) // line_height

        return -1

    def get_choice_start(self):
        count = len(self.manager.get_choices())
        line_height = self.text_handler.get_font(FONT_SIZE).get_height()
        return self.height - count * line_height - 32 # Some offset off the bottom of thee screen

    def is_done(self):
        return self.manager.is_done()

    def reveal_all(self):
        return self.manager.reveal_all()

    def is_finished(self):
        return self.manager.finished

    def get_max_chars(self, line_width):
        return line_width // self.text_handler.average_width(FONT_SIZE)
