import os

FILENAME = os.path.join(os.path.dirname(os.path.abspath(__file__)), "shapes.txt")

def save_shape(shape, filename=FILENAME):
    x1, y1, x2, y2 = shape.get_coords()
    with open(filename, "a", encoding="utf-8") as f:
        f.write(f"{type(shape).__name__}\t{x1}\t{y1}\t{x2}\t{y2}\n")