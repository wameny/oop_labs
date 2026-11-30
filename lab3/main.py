import tkinter as tk
from tkinter import messagebox
from shape_editor import ShapeObjectsEditor
from toolbar import Toolbar

class Main:
    def __init__(self, root):
        self.root = root
        self.root.title('Graphic editor')
        self.root.geometry('1000x600')

        self.toolbar = Toolbar(root)
        self.toolbar.pack(side=tk.TOP, fill=tk.X)

        self.canvas = tk.Canvas(root, width=800, height=600, bg="white")
        self.canvas.pack(fill=tk.BOTH, expand=True)

        self.editor = ShapeObjectsEditor(self.canvas)

        self.canvas.bind("<Button-1>", self.editor.on_lb_down)
        self.canvas.bind("<B1-Motion>", self.editor.on_mouse_move)
        self.canvas.bind("<ButtonRelease-1>", self.editor.on_lb_up)

        menu = tk.Menu(root)
        root.config(menu=menu)

        file_menu = tk.Menu(menu, tearoff=0)
        file_menu.add_command(label="Вихід", command=root.destroy)
        menu.add_cascade(label="Файл", menu=file_menu)

        object_menu = tk.Menu(menu, tearoff=0)
        object_menu.add_command(label='Крапка', command=self.on_point)
        object_menu.add_command(label='Лінія', command=self.on_line)
        object_menu.add_command(label='Прямокутник', command=self.on_rectangle)
        object_menu.add_command(label='Еліпс', command=self.on_ellipse)
        menu.add_cascade(label='Об`єкти', menu=object_menu)

        info_menu = tk.Menu(menu, tearoff=0)
        info_menu.add_command(label='Про програму', command=lambda: messagebox.showinfo("Про програму", "Лабораторна робота 3"))
        menu.add_cascade(label='Довідка', menu=info_menu)

        self.toolbar.add_button('point', 'point.png', 'Крапка', self.on_point)
        self.toolbar.add_button('line', 'line.png', 'Лінія', self.on_line)
        self.toolbar.add_button('rect', 'rectangle.png', 'Прямокутник', self.on_rectangle)
        self.toolbar.add_button('ellipse', 'ellipse.png', 'Еліпс', self.on_ellipse)

    def on_point(self):
        self.editor.start_point_editor()
        self.set_mode('point', 'Режим вводу крапок')

    def on_line(self):
        self.editor.start_line_editor()
        self.set_mode('line', 'Режим вводу ліній')

    def on_rectangle(self):
        self.editor.start_rectangle_editor()
        self.set_mode('rect', 'Режим вводу прямокутників')

    def on_ellipse(self):
        self.editor.start_ellipse_editor()
        self.set_mode('ellipse', 'Режим вводу еліпсів')

    def set_mode(self, key, title):
        self.toolbar.set_active(key)
        self.root.title(title)

if __name__ == '__main__':
    root = tk.Tk()
    main = Main(root)
    root.mainloop()