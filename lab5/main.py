import tkinter as tk
from tkinter import messagebox, filedialog
from my_editor import MyEditor
from my_table import MyTable
from shape_file import reset_file, save_shape, save_all, load_shapes
from toolbar import Toolbar
from point_shape import PointShape
from line_shape import LineShape
from rectangle_shape import RectangleShape
from ellipse_shape import EllipseShape
from line_oo_shape import LineOOShape
from cube_shape import CubeShape

SHAPES = {
    'point': 'Режим вводу крапок',
    'line': 'Режим вводу ліній',
    'rect': 'Режим вводу прямокутників',
    'ellipse': 'Режим вводу еліпсів',
    'line_oo': 'Режим вводу ліній з кружечками',
    'cube': 'Режим вводу кубів',
}

SHAPE_CLASSES = {
    'point': PointShape,
    'line': LineShape,
    'rect': RectangleShape,
    'ellipse': EllipseShape,
    'line_oo': LineOOShape,
    'cube': CubeShape,
}

FILE_TYPES = [("Текстові файли", "*.txt"), ("Усі файли", "*.*")]

class Main:
    def __init__(self, root):
        self.root = root
        self.root.title('Graphic editor')
        self.root.geometry('1000x600')

        self.toolbar = Toolbar(root)
        self.toolbar.pack(side=tk.TOP, fill=tk.X)

        self.canvas = tk.Canvas(root, width=800, height=600, bg="white")
        self.canvas.pack(fill=tk.BOTH, expand=True)

        self.editor = MyEditor.get_instance()
        self.editor.set_canvas(self.canvas)
        self.editor.set_on_shape_added(self.on_shape_added)

        self.table = None

        try:
            reset_file()
        except OSError as e:
            messagebox.showerror("Помилка файлу", str(e))

        self.canvas.bind("<Button-1>", self.on_lb_down)
        self.canvas.bind("<B1-Motion>", self.on_mouse_move)
        self.canvas.bind("<ButtonRelease-1>", self.on_lb_up)

        menu = tk.Menu(root)
        root.config(menu=menu)

        file_menu = tk.Menu(menu, tearoff=0)
        file_menu.add_command(label="Відкрити...", command=self.on_open)
        file_menu.add_command(label="Зберегти як...", command=self.on_save_as)
        file_menu.add_separator()
        file_menu.add_command(label="Вихід", command=self.on_exit)
        menu.add_cascade(label="Файл", menu=file_menu)

        object_menu = tk.Menu(menu, tearoff=0)
        object_menu.add_command(label='Крапка', command=lambda: self.on_select_shape('point'))
        object_menu.add_command(label='Лінія', command=lambda: self.on_select_shape('line'))
        object_menu.add_command(label='Прямокутник', command=lambda: self.on_select_shape('rect'))
        object_menu.add_command(label='Еліпс', command=lambda: self.on_select_shape('ellipse'))
        object_menu.add_command(label='Лінія з кружечками', command=lambda: self.on_select_shape('line_oo'))
        object_menu.add_command(label='Куб', command=lambda: self.on_select_shape('cube'))
        menu.add_cascade(label='Об`єкти', menu=object_menu)

        window_menu = tk.Menu(menu, tearoff=0)
        window_menu.add_command(label="Таблиця об'єктів", command=self.on_toggle_table)
        menu.add_cascade(label='Вікно', menu=window_menu)

        info_menu = tk.Menu(menu, tearoff=0)
        info_menu.add_command(label='Про програму', command=lambda: messagebox.showinfo("Про програму", "Лабораторна робота 5"))
        menu.add_cascade(label='Довідка', menu=info_menu)

        self.toolbar.add_button('point', 'point.png', 'Крапка', command=lambda: self.on_select_shape('point'))
        self.toolbar.add_button('line', 'line.png', 'Лінія', command=lambda: self.on_select_shape('line'))
        self.toolbar.add_button('rect', 'rectangle.png', 'Прямокутник', command=lambda: self.on_select_shape('rect'))
        self.toolbar.add_button('ellipse', 'ellipse.png', 'Еліпс', command=lambda: self.on_select_shape('ellipse'))
        self.toolbar.add_button('line_oo', 'lineoo.png', 'Лінія з двома кружечками', command=lambda: self.on_select_shape('line_oo'))
        self.toolbar.add_button('cube', 'cube.png', 'Куб', command=lambda: self.on_select_shape('cube'))

    def on_lb_down(self, event):
        self.editor.on_lb_down(event)

    def on_mouse_move(self, event):
        self.editor.on_mouse_move(event)

    def on_lb_up(self, event):
        self.editor.on_lb_up(event)

    def start(self, shape):
        self.editor.start(shape)

    def on_select_shape(self, shape_type):
        shape_class = SHAPE_CLASSES.get(shape_type)
        if shape_class is not None:
            self.start(shape_class())
            self.set_mode(shape_type, SHAPES.get(shape_type))

    def set_mode(self, key, title):
        self.toolbar.set_active(key)
        self.root.title(title)

    def add_shape_to_table(self, shape):
        x1, y1, x2, y2 = shape.get_coords()
        self.table.add(shape.NAME, x1, y1, x2, y2)

    def sync_working_file(self):
        try:
            save_all(self.editor.get_shapes())
        except OSError as e:
            messagebox.showerror("Помилка запису", str(e))

    def on_shape_added(self, shape):
        try:
            save_shape(shape)
        except OSError as e:
            messagebox.showerror("Помилка запису", str(e))
        if self.table is not None:
            self.add_shape_to_table(shape)

    def on_open(self):
        path = filedialog.askopenfilename(title="Відкрити файл фігур", filetypes=FILE_TYPES)
        if not path:
            return
        if self.load_from_file(path):
            self.sync_working_file()

    def on_save_as(self):
        path = filedialog.asksaveasfilename(title="Зберегти як", defaultextension=".txt",
                                            filetypes=FILE_TYPES)
        if not path:
            return
        try:
            save_all(self.editor.get_shapes(), path)
        except OSError as e:
            messagebox.showerror("Помилка запису", str(e))

    def load_from_file(self, filename):
        registry = {cls.__name__: cls for cls in SHAPE_CLASSES.values()}
        try:
            shapes, skipped = load_shapes(registry, filename)
        except (OSError, UnicodeDecodeError) as e:
            messagebox.showerror("Помилка читання", str(e))
            return False

        if skipped and not shapes:
            messagebox.showerror("Завантаження", "Файл не схожий на файл з фігурами.")
            return False

        loaded = self.editor.set_shapes(shapes)

        if self.table is not None:
            self.table.clear()
            for shape in loaded:
                self.add_shape_to_table(shape)

        notes = []
        if skipped:
            notes.append(f"Пропущено пошкоджених рядків: {skipped}.")
        if len(loaded) < len(shapes):
            notes.append(f"Завантажено лише {len(loaded)} з {len(shapes)} (ліміт фігур).")
        if notes:
            messagebox.showwarning("Завантаження", "\n".join(notes))
        return True

    def on_toggle_table(self):
        if self.table is not None:
            self.table.close()
        else:
            self.table = MyTable(self.root,
                                 on_close=self.on_table_closed,
                                 on_select=self.on_table_select,
                                 on_delete=self.on_table_delete)
            for shape in self.editor.get_shapes():
                self.add_shape_to_table(shape)

    def on_table_select(self, index):
        self.editor.highlight(index)

    def on_table_delete(self, index):
        if not self.editor.remove_shape(index):
            return
        if self.table is not None:
            self.table.remove(index)
        self.sync_working_file()

    def on_table_closed(self):
        self.table = None
        self.editor.highlight(None)

    def on_exit(self):
        if self.table is not None:
            self.table.close()
        self.editor.close()
        self.root.destroy()

if __name__ == '__main__':
    root = tk.Tk()
    main = Main(root)
    root.mainloop()