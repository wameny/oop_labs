import tkinter as tk
from tkinter import ttk

class MyTable:
    COLUMNS = ("name", "x1", "y1", "x2", "y2")
    HEADERS = ("Назва", "x1", "y1", "x2", "y2")

    def __init__(self, parent, on_close=None, on_select=None, on_delete=None):
        self._on_close = on_close
        self._on_select = on_select
        self._on_delete = on_delete

        self._window = tk.Toplevel(parent)
        self._window.title("Таблиця об'єктів")
        self._window.geometry("420x300")
        self._window.protocol("WM_DELETE_WINDOW", self.close)

        buttons = tk.Frame(self._window)
        buttons.pack(side=tk.BOTTOM, pady=4)
        tk.Button(buttons, text="Видалити", command=self._handle_delete).pack(side=tk.LEFT, padx=4)
        tk.Button(buttons, text="Закрити", command=self.close).pack(side=tk.LEFT, padx=4)

        self._tree = ttk.Treeview(self._window, columns=self.COLUMNS,
                                  show="headings", selectmode="browse")
        for col, head in zip(self.COLUMNS, self.HEADERS):
            self._tree.heading(col, text=head)
            self._tree.column(col, width=150 if col == "name" else 60, anchor="center")
        self._tree.bind("<<TreeviewSelect>>", self._handle_select)
        self._tree.bind("<Delete>", self._handle_delete)

        scroll = ttk.Scrollbar(self._window, orient="vertical", command=self._tree.yview)
        self._tree.configure(yscrollcommand=scroll.set)

        self._tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scroll.pack(side=tk.RIGHT, fill=tk.Y)

    def _handle_select(self, event):
        if self._on_select is None:
            return
        sel = self._tree.selection()
        self._on_select(self._tree.index(sel[0]) if sel else None)

    def _handle_delete(self, event=None):
        if self._on_delete is None:
            return
        sel = self._tree.selection()
        if sel:
            self._on_delete(self._tree.index(sel[0]))

    def add(self, name, x1, y1, x2, y2):
        item = self._tree.insert("", tk.END, values=(name, x1, y1, x2, y2))
        self._tree.see(item)

    def remove(self, index):
        children = self._tree.get_children()
        if 0 <= index < len(children):
            self._tree.delete(children[index])

    def clear(self):
        self._tree.delete(*self._tree.get_children())

    def close(self):
        if self._window is not None:
            self._window.destroy()
            self._window = None
            if self._on_close:
                self._on_close()