import os
from src.main.constants import DIALOGUE_SPEED
from bink.story import story_from_file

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

    def is_done(self):
        return not self.story.can_continue() and not self.choices

    def advance(self):
        self.lines = []
        while self.story.can_continue():
            self.lines.append(self.story.cont())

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

        if self.visible_chars + 1 >= len(line):
            interval = 1000 / DIALOGUE_SPEED
        else:
            interval = 1000 / self.get_character_delay(line[self.visible_chars + 1])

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
            return DIALOGUE_SPEED * 8

        if char in ",;:":
            return DIALOGUE_SPEED * 4

        if char.isspace():
            return DIALOGUE_SPEED * 1.5

        return DIALOGUE_SPEED

if __name__=="__main__":
    d = DialogueManager("test.ink.json")
    print(d.get_lines())
    d.advance()
    while not d.is_done():
        for l in d.get_lines():
            print(l)
        print("-----------")
        for i, c in enumerate(d.get_choices()):
            print(f"{i}: {c}")
        x = input()
        if x.isdigit() and int(x) < len(d.get_choices()):
            d.choose(int(x))
            d.advance()
