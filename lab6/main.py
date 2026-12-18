import os
import subprocess
import sys
import time
import tkinter as tk
from enum import IntEnum
from tkinter import messagebox

from common import place_window
from netmsg import is_running, listen, send

DIR = os.path.dirname(os.path.abspath(__file__))
TIMEOUT_MS = 8000
MAX_N = 5000


class St(IntEnum):
    IDLE = 0
    PARAMS = 1
    LAUNCH2 = 2
    KNOWN2 = 3
    SENT2 = 4
    DONE2 = 5
    LAUNCH3 = 6
    KNOWN3 = 7
    SENT3 = 8
    DONE3 = 9


LAUNCH = {2: St.LAUNCH2, 3: St.LAUNCH3}
KNOWN = {2: St.KNOWN2, 3: St.KNOWN3}
SENT = {2: St.SENT2, 3: St.SENT3}
WAITING = {St.LAUNCH2, St.SENT2, St.LAUNCH3, St.SENT3}
DESCR = {
    St.IDLE: "початковий, очікую введення",
    St.PARAMS: "параметри введені",
    St.LAUNCH2: "Object2 викликано, чекаю його готовності",
    St.KNOWN2: "Object2 відомий",
    St.SENT2: "параметри надіслані Object2, чекаю результат",
    St.DONE2: "результат Object2 готовий",
    St.LAUNCH3: "Object3 викликано, чекаю його готовності",
    St.KNOWN3: "Object3 відомий",
    St.SENT3: "команду надіслано Object3, чекаю результат",
    St.DONE3: "результат Object3 готовий",
}


class AskDialog(tk.Toplevel):
    def __init__(self, parent):
        super().__init__(parent)
        self.title("Параметри")
        self.resizable(False, False)
        self.transient(parent)
        self.result = None
        self.entries = []
        for i, (label, default) in enumerate([("n (кількість)", "20"), ("Min", "0"), ("Max", "100")]):
            tk.Label(self, text=label).grid(row=i, column=0, padx=8, pady=4, sticky="e")
            e = tk.Entry(self, width=14)
            e.insert(0, default)
            e.grid(row=i, column=1, padx=8, pady=4)
            self.entries.append(e)
        btns = tk.Frame(self)
        btns.grid(row=3, column=0, columnspan=2, pady=8)
        tk.Button(btns, text="Виконати", command=self.ok).pack(side="left", padx=4)
        tk.Button(btns, text="Скасувати", command=self.destroy).pack(side="left", padx=4)
        self.bind("<Return>", lambda e: self.ok())
        self.bind("<Escape>", lambda e: self.destroy())
        self.entries[0].focus_set()
        self.grab_set()
        self.wait_window()

    def ok(self):
        try:
            n = int(self.entries[0].get())
            vmin = float(self.entries[1].get().replace(",", "."))
            vmax = float(self.entries[2].get().replace(",", "."))
            if not 1 <= n <= MAX_N or vmin > vmax:
                raise ValueError
        except ValueError:
            messagebox.showerror("Помилка", f"n — ціле від 1 до {MAX_N}; Min ≤ Max (числа).", parent=self)
            return
        self.result = (n, vmin, vmax)
        self.destroy()


class App:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Lab6")

        self.state = St.IDLE
        self.timer = None
        self.n = self.vmin = self.vmax = None

        menubar = tk.Menu(self.root)
        self.task_menu = tk.Menu(menubar, tearoff=0)
        self.task_menu.add_command(label="Виконати…", command=self.run)
        self.task_menu.add_separator()
        self.task_menu.add_command(label="Вихід", command=self.on_close)
        menubar.add_cascade(label="Завдання", menu=self.task_menu)
        self.root.config(menu=menubar)

        self.lbl = tk.Label(self.root, anchor="w", font=("Segoe UI", 11, "bold"))
        self.lbl.pack(fill="x", padx=8, pady=(6, 2))
        self.txt = tk.Text(self.root, height=6, state="disabled")
        self.txt.pack(fill="both", expand=True, padx=8, pady=(0, 8))
        place_window(self.root, 1)

        self.root.protocol("WM_DELETE_WINDOW", self.on_close)
        try:
            self.srv = listen(self.root, 1, self.on_message)
        except OSError:
            messagebox.showerror("Lab6", "Lab6 уже запущено (порт зайнятий).")
            self.root.destroy()
            sys.exit(1)
        self.set_state(St.IDLE)

    def log(self, text):
        self.txt.config(state="normal")
        self.txt.insert("end", f"{time.strftime('%H:%M:%S')}  {text}\n")
        self.txt.see("end")
        self.txt.config(state="disabled")

    def set_state(self, st):
        self.state = st
        if self.timer:
            self.root.after_cancel(self.timer)
            self.timer = None
        if st in WAITING:
            self.timer = self.root.after(TIMEOUT_MS, self.on_timeout)
        self.lbl.config(text=f"Стан {int(st)}: {DESCR[st]}")
        self.log(f"→ стан {int(st)}: {DESCR[st]}")

    def enable_menu(self, on):
        self.task_menu.entryconfig(0, state="normal" if on else "disabled")

    def fail(self, reason):
        self.log(f"ПОМИЛКА: {reason}")
        self.set_state(St.IDLE)
        self.enable_menu(True)
        messagebox.showerror("Lab6", reason)

    def on_timeout(self):
        self.timer = None
        self.fail(f"Немає відповіді (стан {int(self.state)}). Перевір Object2/Object3.")

    def run(self):
        if self.state != St.IDLE:
            return
        res = AskDialog(self.root).result
        if res:
            self.start_run(*res)

    def start_run(self, n, vmin, vmax):
        self.n, self.vmin, self.vmax = n, vmin, vmax
        self.enable_menu(False)
        self.set_state(St.PARAMS)
        self.locate(2)

    def locate(self, num):
        if is_running(num):
            self.log(f"Object{num} уже працює")
            self.set_state(KNOWN[num])
            self.send_params(num)
        else:
            self.log(f"Object{num} не знайдено, запускаю")
            subprocess.Popen([sys.executable, os.path.join(DIR, f"object{num}.py")])
            self.set_state(LAUNCH[num])

    def send_params(self, num):
        if num == 2:
            ok = send(2, {"type": "PARAMS", "n": self.n, "min": self.vmin, "max": self.vmax})
        else:
            ok = send(3, {"type": "PROCESS", "n": self.n})
        if not ok:
            return self.fail(f"Не вдалося надіслати повідомлення Object{num}")
        self.set_state(SENT[num])

    def on_message(self, msg):
        t = msg.get("type")
        num = msg.get("from")
        self.log(f"← отримано {msg}")
        if t == "READY" and num in LAUNCH and self.state == LAUNCH[num]:
            self.set_state(KNOWN[num])
            self.send_params(num)
        elif t == "DONE" and num in SENT and self.state == SENT[num]:
            if msg.get("code") != 0:
                return self.fail(f"Object{num} повідомив про помилку (код {msg.get('code')})")
            if num == 2:
                self.set_state(St.DONE2)
                self.locate(3)
            else:
                self.set_state(St.DONE3)
                self.log("Роботу завершено")
                self.set_state(St.IDLE)
                self.enable_menu(True)
                
    def on_close(self):
        for num in (2, 3):
            send(num, {"type": "QUIT"})
        self.srv.close()
        self.root.destroy()


if __name__ == "__main__":
    App().root.mainloop()