from editor import PointEditor, LineEditor, RectangleEditor, EllipseEditor

MAX_SHAPES = 127

class ShapeObjectsEditor:
    def __init__(self, canvas):
        self._canvas = canvas
        self._shapes = []
        self._editor = None

    def start_point_editor(self):
        self.shape_editor(PointEditor, 'point')

    def start_line_editor(self):
        self.shape_editor(LineEditor, 'line')

    def start_rectangle_editor(self):
        self.shape_editor(RectangleEditor, 'rect')

    def start_ellipse_editor(self):
        self.shape_editor(EllipseEditor, 'ellipse')

    def on_lb_down(self, event):
        if self._editor is not None:
            self._editor.on_lb_down(event)

    def on_lb_up(self, event):
        if self._editor is not None:
            self._editor.on_lb_up(event)

    def on_mouse_move(self, event):
        if self._editor is not None:
            self._editor.on_mouse_move(event)

    def add_shape(self, shape):
        if len(self._shapes) < MAX_SHAPES:
            self._shapes.append(shape)

    def on_paint(self):
        self._canvas.delete("all")
        for shape in self._shapes:
            shape.show(self._canvas)

    def shape_editor(self, editor_class, mode):
        self._editor = editor_class(self, self._canvas)