import os
from bink.story import story_from_file

class DialogueManager:
    def __init__(self, filename):
        self.story = story_from_file(os.path.join("resources", "dialogue", filename))
        self.lines = []
        self.choices = []

    def get_lines(self):
        return self.lines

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
        self.story.choose_choice_index(index)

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
