import matplotlib.pyplot as plt
from skimage.draw import line

# --- fonctions ---
def bresenham(x0, y0, x1, y1):
    points = []
    dx = abs(x1 - x0)
    dy = abs(y1 - y0)
    sx = 1 if x0 < x1 else -1
    sy = 1 if y0 < y1 else -1
    err = dx - dy

    while True:
        points.append((x0, y0))
        if x0 == x1 and y0 == y1:
            break
        e2 = 2 * err
        if e2 > -dy:
            err -= dy
            x0 += sx
        if e2 < dx:
            err += dx
            y0 += sy
    return points

def line_skimage(x0, y0, x1, y1):
    rr, cc = line(y0, x0, y1, x1)
    return [(int(x), int(y)) for x, y in zip(cc, rr)]

# --- points ---
p_start = (0, 0)
p_end = (8, 5)

# --- calcul ---
p1 = bresenham(*p_start, *p_end)
p2 = line_skimage(*p_start, *p_end)

x1, y1 = zip(*p1)
x2, y2 = zip(*p2)

# --- affichage ---
plt.figure()

# Ligne théorique entre p1 et p2
plt.plot([p_start[0], p_end[0]], [p_start[1], p_end[1]],
         linestyle='--', label="Segment idéal")

# Bresenham
plt.scatter(x1, y1, s=80, label="Bresenham (manuel)")

# scikit-image
plt.scatter(x2, y2, marker='x', s=100, label="scikit-image")

# Points de départ et d'arrivée
plt.scatter(*p_start, s=120, marker='s', label="Point départ")
plt.scatter(*p_end, s=120, marker='s', label="Point arrivée")

plt.legend()
plt.title("Comparaison des segments")
plt.grid()

plt.gca().set_aspect('equal')
plt.xlim(left=0)
plt.ylim(bottom=0)

plt.show()
