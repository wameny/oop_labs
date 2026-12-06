from shape import Shape
from line_shape import LineShape
from rectangle_shape import RectangleShape

class CubeShape(RectangleShape, LineShape):
    NAME = 'Cube'

    def __init__(self):
        super().__init__()
        self._fill = ''

    def set(self, x1, y1, x2, y2):
        Shape.set(self, x1, y1, x2, y2)

    def show(self, canvas, rubber=False):
        x1, y1, x2, y2 = self._x1, self._y1, self._x2, self._y2
        off = min(abs(x2 - x1), abs(y2 - y1)) // 3

        self.set(x1 + off, y1 - off, x2 + off, y2 - off)
        RectangleShape.show(self, canvas, rubber)

        for x, y in ((x1, y1), (x2, y1), (x1, y2), (x2, y2)):
            self.set(x, y, x + off, y - off)
            LineShape.show(self, canvas, rubber)

        self.set(x1, y1, x2, y2)
        RectangleShape.show(self, canvas, rubber)