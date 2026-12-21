# Simple class to store some basic creature data when loading from .tmx
class CreatureData:
    def __init__(self, creature, pos, is_active=True):
        self.creature = creature
        self.pos = pos
        self.is_active = is_active
