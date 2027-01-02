from pygame.time import Clock

_clock = None
def get_clock():
    global _clock
    if not _clock:
        _clock = Clock()
    return _clock
