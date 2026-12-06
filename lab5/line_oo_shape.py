import math
from line_shape import LineShape
from ellipse_shape import EllipseShape

R = 5

class LineOOShape(LineShape, EllipseShape):
    NAME = 'Line with ellipses'

    def __init__(self):
        super().__init__()

    def show(self, canvas, rubber=False):
        x1, y1, x2, y2 = self._x1, self._y1, self._x2, self._y2

        dx = x2 - x1
        dy = y2 - y1
        d = math.hypot(dx, dy)
        if d > 2 * R:
            k = R / d
            self._x1, self._y1 = x1 + dx * k, y1 + dy * k
            self._x2, self._y2 = x2 - dx * k, y2 - dy * k
            LineShape.show(self, canvas, rubber)

        self._x1, self._y1, self._x2, self._y2 = x1 - R, y1 - R, x1 + R, y1 + R
        EllipseShape.show(self, canvas, rubber)

        self._x1, self._y1, self._x2, self._y2 = x2 - R, y2 - R, x2 + R, y2 + R
        EllipseShape.show(self, canvas, rubber)

        self._x1, self._y1, self._x2, self._y2 = x1, y1, x2, y2