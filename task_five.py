from task_four import build_tree
from visualise_tree import draw_tree
from matplotlib import colormaps
from collections import deque

def count_nodes(node):
    if node is None:
        return 0
    return 1 + count_nodes(node.left) + count_nodes(node.right)


def dfs_colored(root):
    """DFS traversal that updates node color as we visit nodes"""
    if root is None:
        return []

    total_nodes = count_nodes(root)
    stack = [root]
    visited = 0  # counter for traversal order
    cmap = colormaps["Blues"]  # single-color shades

    while stack:
        node = stack.pop()

        # Assign color dynamically based on visit order
        color_val = 1.0 - (visited / max(total_nodes - 1, 1))
        node.color = cmap(color_val)
        visited += 1

        # Continue DFS (pre-order)
        if node.right:
            stack.append(node.right)
        if node.left:
            stack.append(node.left)

    return root  # colored tree


def bfs_colored(root):
    """BFS traversal that updates node color as we visit nodes"""
    if root is None:
        return []

    total_nodes = count_nodes(root)

    queue = deque([root])
    visited = 0
    cmap = colormaps["Greens"]

    while queue:
        node = queue.popleft()

        # Assign color dynamically
        color_val = 1.0 - (visited / max(total_nodes - 1, 1))
        node.color = cmap(color_val)
        visited += 1

        if node.left:
            queue.append(node.left)
        if node.right:
            queue.append(node.right)

    return root


if __name__ == "__main__":
    root = build_tree(['A', 'B', 'C', 'D', 'E', 'F', 'G'])
    draw_tree(dfs_colored(root))
    draw_tree(bfs_colored(root))

