import tkinter as tk
from tkinter import ttk

COLS = 5


LAYOUT = {
    1: (0.0, 0.62, 1.0, 0.28),
    2: (0.0, 0.0,  0.5, 0.58),
    3: (0.5, 0.0,  0.5, 0.58),
}


def place_window(root, num):
    sw, sh = root.winfo_screenwidth(), root.winfo_screenheight()
    fx, fy, fw, fh = LAYOUT[num]
    root.geometry(f"{int(sw * fw)}x{int(sh * fh)}+{int(sw * fx)}+{int(sh * fy)}")


class ResultWindow:
    def __init__(self, num, title, hint, cols=COLS):
        self.num = num
        self.cols = cols
        self.root = tk.Tk()
        self.root.title(title)
        self.info = tk.Label(self.root, text=hint, anchor="w")
        self.info.pack(fill="x", padx=6, pady=4)
        self.tree = self._build_table()
        place_window(self.root, num)

    def _build_table(self):
        frame = ttk.Frame(self.root)
        tree = ttk.Treeview(frame, columns=[f"c{i}" for i in range(self.cols)],
                            show="headings")
        for i in range(self.cols):
            tree.heading(f"c{i}", text=str(i + 1))
            tree.column(f"c{i}", width=90, anchor="e")
        sb = ttk.Scrollbar(frame, orient="vertical", command=tree.yview)
        tree.configure(yscrollcommand=sb.set)
        tree.pack(side="left", fill="both", expand=True)
        sb.pack(side="right", fill="y")
        frame.pack(fill="both", expand=True, padx=6, pady=(0, 6))
        return tree

    def bring_front(self):
        self.root.deiconify()
        self.root.lift()
        self.root.attributes("-topmost", True)
        self.root.after(300, lambda: self.root.attributes("-topmost", False))

    def show(self, values, caption):
        self.info.config(text=caption)
        self.bring_front()
        place_window(self.root, self.num)
        self.tree.delete(*self.tree.get_children())
        for i in range(0, len(values), self.cols):
            self.tree.insert("", "end",
                             values=[f"{v:.3f}" for v in values[i:i + self.cols]])