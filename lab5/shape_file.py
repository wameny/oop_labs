import os

FILENAME = os.path.join(os.path.dirname(os.path.abspath(__file__)), "shapes.txt")

def _format(shape):
    x1, y1, x2, y2 = shape.get_coords()
    return f"{type(shape).__name__}\t{x1}\t{y1}\t{x2}\t{y2}\n"

def reset_file(filename=FILENAME):
    with open(filename, "w", encoding="utf-8"):
        pass

def save_shape(shape, filename=FILENAME):
    with open(filename, "a", encoding="utf-8") as f:
        f.write(_format(shape))

def save_all(shapes, filename=FILENAME):
    with open(filename, "w", encoding="utf-8") as f:
        for shape in shapes:
            f.write(_format(shape))

def load_shapes(registry, filename=FILENAME):
    shapes = []
    skipped = 0
    with open(filename, encoding="utf-8") as f:
        for line in f:
            line = line.rstrip("\n")
            if not line.strip():
                continue
            parts = line.split("\t")
            shape_class = registry.get(parts[0]) if len(parts) == 5 else None
            if shape_class is None:
                skipped += 1
                continue
            try:
                coords = [int(p) for p in parts[1:]]
            except ValueError:
                skipped += 1
                continue
            shape = shape_class()
            shape.set_coords(*coords)
            shapes.append(shape)
    return shapes, skipped