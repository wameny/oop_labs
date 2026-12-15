import copy

MAX_SHAPES = 127
HIGHLIGHT_COLOR = "red"

class MyEditor:
    _instance = None

    def __init__(self):
        if MyEditor._instance is not None:
            raise RuntimeError("MyEditor є Singleton, використовуйте MyEditor.get_instance()")
        self._canvas = None
        self._shapes = None
        self._shape = None
        self._selected = None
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
        self._selected = None
        self.on_paint()
        return list(self._shapes)

    def remove_shape(self, index):
        if not (self._shapes and 0 <= index < len(self._shapes)):
            return False
        del self._shapes[index]
        self._selected = None
        self.on_paint()
        return True

    def highlight(self, index):
        if index is not None and not (self._shapes and 0 <= index < len(self._shapes)):
            index = None
        self._selected = index
        self.on_paint()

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
        if not self._shapes:
            return
        for i, shape in enumerate(self._shapes):
            if i == self._selected:
                before = set(self._canvas.find_all())
                shape.show(self._canvas)
                for item in set(self._canvas.find_all()) - before:
                    self._highlight_item(item)
            else:
                shape.show(self._canvas)

    def _highlight_item(self, item):
        if self._canvas.type(item) == "line":
            self._canvas.itemconfigure(item, fill=HIGHLIGHT_COLOR, width=3)
        else:
            self._canvas.itemconfigure(item, outline=HIGHLIGHT_COLOR, width=3)

    def close(self):
        self._shapes = None
        self._shape = None
        self._selected = None