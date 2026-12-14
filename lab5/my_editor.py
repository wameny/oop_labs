import copy

MAX_SHAPES = 127

class MyEditor:
    _instance = None

    def __init__(self):
        if MyEditor._instance is not None:
            raise RuntimeError("MyEditor є Singleton, використовуйте MyEditor.get_instance()")
        self._canvas = None
        self._shapes = None
        self._shape = None
        self._x1 = 0
        self._y1 = 0
        self._on_shape_added = None
        MyEditor._instance = self

    @classmethod
    def get_instance(cls):
        if cls._instance is None:
            cls()
        return cls._instance

    def set_canvas(self, canvas):
        self._canvas = canvas

    def set_on_shape_added(self, callback):
        self._on_shape_added = callback

    def get_shapes(self):
        return list(self._shapes) if self._shapes else []

    def set_shapes(self, shapes):
        self._shapes = list(shapes)[:MAX_SHAPES]
        self.on_paint()
        return list(self._shapes)

    def start(self, shape):
        self._shape = shape

    def on_lb_down(self, event):
        self._x1 = event.x
        self._y1 = event.y

    def on_mouse_move(self, event):
        if self._shape is None:
            return
        self._canvas.delete("rubber")
        self._shape.set(self._x1, self._y1, event.x, event.y)
        self._shape.show(self._canvas, rubber=True)

    def on_lb_up(self, event):
        if self._shape is None:
            return
        self._canvas.delete("rubber")
        self._shape.set(self._x1, self._y1, event.x, event.y)
        new_shape = copy.copy(self._shape)
        added = self._add_shape(new_shape)
        self.on_paint()
        if added and self._on_shape_added:
            self._on_shape_added(new_shape)

    def _add_shape(self, shape):
        if self._shapes is None:
            self._shapes = []
        if len(self._shapes) < MAX_SHAPES:
            self._shapes.append(shape)
            return True
        return False

    def on_paint(self):
        self._canvas.delete("all")
        if self._shapes:
            for shape in self._shapes:
                shape.show(self._canvas)

    def close(self):
        self._shapes = None
        self._shape = None