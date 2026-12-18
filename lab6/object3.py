import tkinter as tk

from common import ResultWindow
from netmsg import listen, send

NUM = 3

def sort_values(values):
    return sorted(values)

def main():
    win = ResultWindow(NUM, "Object3", "Очікую команду від Lab6…")
    root = win.root

    def reply(code):
        send(1, {"type": "DONE", "from": NUM, "code": code})

    def work(msg):
        try:
            n = int(msg["n"])
            values = [float(s) for s in root.clipboard_get().split()]
            if len(values) != n:
                raise ValueError
        except (KeyError, TypeError, ValueError, tk.TclError):
            reply(1)
            return

        values = sort_values(values)
        win.show(values, f"Відсортовано за зростанням, n = {n}")
        reply(0)

    def on_msg(msg):
        t = msg.get("type")
        if t == "PROCESS":
            work(msg)
        elif t == "QUIT":
            root.destroy()

    try:
        srv = listen(root, NUM, on_msg)
    except OSError:
        print(f"Object{NUM} уже запущено (порт зайнятий)")
        root.destroy()
        return

    root.after(150, lambda: send(1, {"type": "READY", "from": NUM}))

    root.mainloop()
    srv.close()


if __name__ == "__main__":
    main()