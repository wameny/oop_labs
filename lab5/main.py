import tkinter as tk
from tkinter import messagebox
from my_editor import MyEditor
from toolbar import Toolbar
from point_shape import PointShape
from line_shape import LineShape
from rectangle_shape import RectangleShape
from ellipse_shape import EllipseShape
from line_oo_shape import LineOOShape
from cube_shape import CubeShape

class Main:
    def __init__(self, root):
        self.root = root
        self.root.title('Graphic editor')
        self.root.geometry('1000x600')

        self.toolbar = Toolbar(root)
        self.toolbar.pack(side=tk.TOP, fill=tk.X)

        self.canvas = tk.Canvas(root, width=800, height=600, bg="white")
        self.canvas.pack(fill=tk.BOTH, expand=True)

        self.editor = None

        self.canvas.bind("<Button-1>", self.on_lb_down)
        self.canvas.bind("<B1-Motion>", self.on_mouse_move)
        self.canvas.bind("<ButtonRelease-1>", self.on_lb_up)

        menu = tk.Menu(root)
        root.config(menu=menu)

        file_menu = tk.Menu(menu, tearoff=0)
        file_menu.add_command(label="Вихід", command=self.on_exit)
        menu.add_cascade(label="Файл", menu=file_menu)

        object_menu = tk.Menu(menu, tearoff=0)
        object_menu.add_command(label='Крапка', command=self.on_point)
        object_menu.add_command(label='Лінія', command=self.on_line)
        object_menu.add_command(label='Прямокутник', command=self.on_rectangle)
        object_menu.add_command(label='Еліпс', command=self.on_ellipse)
        object_menu.add_command(label='Лінія з кружечками', command=self.on_line_oo)
        object_menu.add_command(label='Куб', command=self.on_cube)
        menu.add_cascade(label='Об`єкти', menu=object_menu)

        info_menu = tk.Menu(menu, tearoff=0)
        info_menu.add_command(label='Про програму', command=lambda: messagebox.showinfo("Про програму", "Лабораторна робота 4"))
        menu.add_cascade(label='Довідка', menu=info_menu)

        self.toolbar.add_button('point', 'point.png', 'Крапка', self.on_point)
        self.toolbar.add_button('line', 'line.png', 'Лінія', self.on_line)
        self.toolbar.add_button('rect', 'rectangle.png', 'Прямокутник', self.on_rectangle)
        self.toolbar.add_button('ellipse', 'ellipse.png', 'Еліпс', self.on_ellipse)
        self.toolbar.add_button('line_oo', 'lineoo.png', 'Лінія з двома кружечками', self.on_line_oo)
        self.toolbar.add_button('cube', 'cube.png', 'Куб', self.on_cube)

    def on_lb_down(self, event):
        if self.editor:
            self.editor.on_lb_down(event)

    def on_mouse_move(self, event):
        if self.editor:
            self.editor.on_mouse_move(event)

    def on_lb_up(self, event):
        if self.editor:
            self.editor.on_lb_up(event)

    def start(self, shape):
        if self.editor is None:
            self.editor = MyEditor(self.canvas)
        self.editor.start(shape)

    def on_point(self):
        self.start(PointShape())
        self.set_mode('point', 'Режим вводу крапок')

    def on_line(self):
        self.start(LineShape())
        self.set_mode('line', 'Режим вводу ліній')

    def on_rectangle(self):
        self.start(RectangleShape())
        self.set_mode('rect', 'Режим вводу прямокутників')

    def on_ellipse(self):
        self.start(EllipseShape())
        self.set_mode('ellipse', 'Режим вводу еліпсів')

    def on_line_oo(self):
        self.start(LineOOShape())
        self.set_mode('line_oo', 'Режим вводу ліній з кружечками')

    def on_cube(self):
        self.start(CubeShape())
        self.set_mode('cube', 'Режим вводу кубів')

    def set_mode(self, key, title):
        self.toolbar.set_active(key)
        self.root.title(title)

    def on_exit(self):
        if self.editor:
            self.editor.close()
            self.editor = None
        self.root.destroy()

if __name__ == '__main__':
    root = tk.Tk()
    main = Main(root)
    root.mainloop()