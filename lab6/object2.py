import random

from common import ResultWindow
from netmsg import listen, send

NUM = 2

def main():
    win = ResultWindow(NUM, "Object2", "Очікую параметри від Lab6…")
    root = win.root

    def reply(code):
        send(1, {"type": "DONE", "from": NUM, "code": code})

    def work(msg):
        try:
            n = int(msg["n"])
            vmin, vmax = float(msg["min"]), float(msg["max"])
            if n < 1 or vmin > vmax:
                raise ValueError
        except (KeyError, TypeError, ValueError):
            reply(1)
            return

        values = [random.uniform(vmin, vmax) for _ in range(n)]
        win.show(values, f"n = {n},  діапазон [{vmin}; {vmax}]")

        root.clipboard_clear()
        root.clipboard_append("\n".join(f"{v:.6f}" for v in values))
        root.update_idletasks()

        reply(0)

    def on_msg(msg):
        t = msg.get("type")
        if t == "PARAMS":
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