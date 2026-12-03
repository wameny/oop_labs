from shape import Shape

class EllipseShape(Shape):
    def __init__(self):
        super().__init__()

    def show(self, canvas):
        canvas.create_oval(self._x1, self._y1, self._x2, self._y2, outline="black", fill="")