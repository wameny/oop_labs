import os
import tkinter as tk

class ToolTip:
    def __init__(self, widget, text):
        self._widget = widget
        self._text = text
        self._window = None

        widget.bind("<Enter>", self.show)
        widget.bind("<Leave>", self.hide)
        widget.bind("<ButtonPress>", self.hide, add="+")

    def show(self, event=None):
        if self._window is not None:
            return

        x = self._widget.winfo_rootx() + 10
        y = self._widget.winfo_rooty() + self._widget.winfo_height() + 4

        self._window = tk.Toplevel(self._widget)
        self._window.wm_overrideredirect(True)
        self._window.wm_geometry(f"+{x}+{y}")
        tk.Label(self._window, text=self._text, bg="#ffffe0",
                 relief=tk.SOLID, borderwidth=1).pack()

    def hide(self, event=None):
        if self._window is not None:
            self._window.destroy()
            self._window = None

class Toolbar(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent, bd=1, relief=tk.RAISED)
        self._buttons = {}

    def add_button(self, key, icon_file, tip, command):
        path = os.path.join(os.path.dirname(__file__), "icons", icon_file)
        image = tk.PhotoImage(file=path)
        button = tk.Button(self, image=image, command=command)
        button.image = image
        button.pack(side=tk.LEFT, padx=2, pady=2)
        ToolTip(button, tip)
        self._buttons[key] = button

    def set_active(self, key):
        for name, button in self._buttons.items():
            button.config(relief=tk.SUNKEN if name == key else tk.RAISED)