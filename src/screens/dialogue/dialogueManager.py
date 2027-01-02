import os
import random
import textwrap
from src.main.constants import DIALOGUE_SPEED
from bink.story import story_from_file
from src.screens.dialogue.textToSpeech import generate_blip

class DialogueManager:
    def __init__(self, filename):
        self.story = story_from_file(os.path.join("resources", "dialogue", filename))
        self.lines = []
        self.choices = []

        # Character-reveal timer
        self.current_line = 0
        self.visible_chars = 0
        self.timer = 0
        self.finished = False

    def get_lines(self):
        return self.lines

    def get_visible(self):
        if self.finished:
            return self.get_lines()

        out = []
        for line in range(self.current_line):
            out.append(self.lines[line])
        out.append(self.lines[self.current_line][:self.visible_chars])
        return out

    def get_choices(self):
        return self.choices

    def global_tags(self):
        return self.story.get_global_tags()

    def current_tags(self):
        return self.story.get_current_tags()

    def get_tag(self, tag_name):
        for tag in self.current_tags():
            if tag.startswith(f"{tag_name}:"):
                return tag.split(":", 1)[1].strip()
        for tag in self.global_tags():
            if tag.startswith(f"{tag_name}:"):
                return tag.split(":", 1)[1].strip()

    def is_done(self):
        return not self.story.can_continue() and not self.choices

    def advance(self, char_width):
        self.lines = []
        while self.story.can_continue():
            new_line = self.story.cont()
            self.lines.extend(textwrap.wrap(new_line, width=char_width, break_long_words=True))

        self.choices = []
        for c in self.story.get_current_choices():
            self.choices.append(c)

    def choose(self, index):
        if self.finished:
            self.story.choose_choice_index(index)
            self.reset()

    def update(self, ms):
        if self.finished:
            return

        self.timer += ms
        line = self.lines[self.current_line]

        if self.visible_chars - 1 < 0:
            interval = 1000 / DIALOGUE_SPEED
        else:
            char = line[self.visible_chars-1]
            interval = 1000 / self.get_character_delay(char)
            self.speak(char)

        if self.timer >= interval:
            self.timer -= interval
            self.visible_chars += 1

            if self.visible_chars >= len(line):
                self.current_line += 1
                self.visible_chars = 0

                if self.current_line >= len(self.lines):
                    self.finished = True

    def reveal_all(self):
        self.finished = True

    def reset(self):
        self.finished = False
        self.current_line = 0
        self.visible_chars = 0
        self.timer = 0

    def get_character_delay(self, char):
        if char in ".!?":
            return DIALOGUE_SPEED / 8

        if char in ",;:":
            return DIALOGUE_SPEED / 4

        if char.isspace():
            return DIALOGUE_SPEED / 1.5

        return DIALOGUE_SPEED

    def speak(self, char):
        if char.isalnum():
            variation = 30
            pitch = 300 + random.randint(
                -variation,
                variation
            )

            generate_blip(
                frequency=pitch,
            ).play()
