from shape import Shape

class PointShape(Shape):
    NAME = 'Point'

    def __init__(self):
        super().__init__()

    def show(self, canvas, rubber=False):
        canvas.create_oval(self._x1, self._y1, self._x1 + 2, self._y1 + 2, fill="black")