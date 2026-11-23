from abc import ABC, abstractmethod


class Shape(ABC):
    label = "Фігура"

    def __init__(self):
        self.x1 = 0
        self.y1 = 0
        self.x2 = 0
        self.y2 = 0

    def set(self, x1, y1, x2, y2):
        self.x1 = x1
        self.y1 = y1
        self.x2 = x2
        self.y2 = y2

    def name(self):
        return self.label

    @abstractmethod
    def Show(self, c, dash="", tags=""):
        pass
