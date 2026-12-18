import json
import socket
import traceback

HOST = "127.0.0.1"
PORTS = {1: 50001, 2: 50002, 3: 50003}

def is_running(num):
    with socket.socket() as s:
        s.settimeout(0.3)
        return s.connect_ex((HOST, PORTS[num])) == 0

def send(num, msg):
    try:
        with socket.create_connection((HOST, PORTS[num]), timeout=1) as s:
            s.sendall((json.dumps(msg) + "\n").encode("utf-8"))
        return True
    except OSError:
        return False

def listen(root, num, handler):
    srv = socket.socket()
    srv.bind((HOST, PORTS[num]))
    srv.listen()
    srv.setblocking(False)

    def poll():
        root.after(50, poll)
        while True:
            try:
                conn, _ = srv.accept()
            except BlockingIOError:
                break
            conn.settimeout(0.5)
            with conn, conn.makefile("r", encoding="utf-8") as f:
                try:
                    line = f.readline()
                except OSError:
                    line = ""
            if line.strip():
                try:
                    handler(json.loads(line))
                except Exception:
                    traceback.print_exc()

    poll()
    return srv