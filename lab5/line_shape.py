from shape import Shape

class LineShape(Shape):
    NAME = 'Line'

    def __init__(self):
            super().__init__()
    
    def show(self, canvas, rubber=False):
        canvas.create_line(self._x1, self._y1, self._x2, self._y2, fill="black", **self._rubber_options(rubber))