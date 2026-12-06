from shape import Shape

class RectangleShape(Shape):
    NAME = 'Rectangle'

    def __init__(self):
        super().__init__()
        self._fill = "#ff00ff"

    def set(self, x1, y1, x2, y2):
        super().set(2 * x1 - x2, 2 * y1 - y2, x2, y2)

    def show(self, canvas, rubber=False):
        canvas.create_rectangle(self._x1, self._y1, self._x2, self._y2, outline="black", fill=self._fill, **self._rubber_options(rubber))
