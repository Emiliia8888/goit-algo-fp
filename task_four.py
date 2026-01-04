from visualise_tree import Node, draw_tree

def build_tree(pile):
    if not pile:
        return None

    root_val = pile.pop()  # top of pile
    root = Node(root_val)

    n = len(pile)
    if n == 0:
        return root

    # Split remaining elements roughly in half for left and right
    mid = n // 2
    left_subpile = pile[:mid]
    right_subpile = pile[mid:]

    # Build children recursively (copy slices to avoid modifying original)
    root.left = build_tree(left_subpile)
    root.right = build_tree(right_subpile)

    return root


if __name__ == "__main__":
    root = build_tree(['A', 'B', 'C', 'D', 'E', 'F', 'G'])
    draw_tree(root)
