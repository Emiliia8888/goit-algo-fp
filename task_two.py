import matplotlib.pyplot as plt
import numpy as np

def draw_square(ax, p, v, color):
    p = np.array(p)
    v = np.array(v)

    # perpendicular vector
    w = np.array([-v[1], v[0]])

    square = np.array([
        p,
        p + v,
        p + v + w,
        p + w
    ])

    ax.fill(square[:, 0], square[:, 1], color=color, edgecolor='black', linewidth=0.3)


def pythagorean_tree(ax, p, v, depth):
    if depth == 0:
        return

    # draw current square
    draw_square(ax, p, v, color=plt.cm.viridis(depth / 12))

    # square geometry
    p = np.array(p)
    v = np.array(v)
    w = np.array([-v[1], v[0]])

    # left child
    v_left = (v + w) / 2
    p_left = p + w

    # right child
    v_right = (v - w) / 2
    p_right = p + v_left + w

    pythagorean_tree(ax, p_left, v_left, depth - 1)
    pythagorean_tree(ax, p_right, v_right, depth - 1)


def draw_tree(depth):
    fig, ax = plt.subplots(figsize=(8, 8))
    ax.set_aspect('equal')
    ax.axis('off')

    # starting square
    start_point = (-0.5, 0)
    start_vector = (1, 0)

    pythagorean_tree(ax, start_point, start_vector, depth)
    plt.show()


if __name__ == "__main__":
    draw_tree(12)
