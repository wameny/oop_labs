from abc import ABC, abstractmethod

class Shape(ABC):
    NAME = "Фігура"
    
    def __init__(self):
        self._x1 = 0
        self._y1 = 0
        self._x2 = 0
        self._y2 = 0

    def set(self, x1, y1, x2, y2):
        self.set_coords(x1, y1, x2, y2)

    def set_coords(self, x1, y1, x2, y2):
        self._x1 = x1
        self._y1 = y1
        self._x2 = x2
        self._y2 = y2

    def get_coords(self):
        return self._x1, self._y1, self._x2, self._y2

    @abstractmethod
    def show(self, canvas, rubber=False):
        pass

    def _rubber_options(self, rubber):
        return {"dash": (4, 4), "tags": "rubber"} if rubber else {}