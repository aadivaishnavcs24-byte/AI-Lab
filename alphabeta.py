def alpha_beta(node, is_max, alpha, beta, path="Root"):
    if isinstance(node, int):
        return node, path
    best = float('-inf') if is_max else float('inf')
    best_path = ""
    for i, child in enumerate(node):
        side = "Left" if i == 0 else "Right"
        value, child_path = alpha_beta(
            child, not is_max, alpha, beta, path + " -> " + side
        )
        if is_max:
            if value > best:
                best, best_path = value, child_path
            alpha = max(alpha, best)
        else:
            if value < best:
                best, best_path = value, child_path
            beta = min(beta, best)
        if alpha >= beta:
            for j in range(i + 1, len(node)):
                print("Pruned:", path, "->",
                      "Left" if j == 0 else "Right", node[j])
            break
    return best, best_path

tree = [
    [[10, 9], [14, 18]],
    [[5, 4], [50, 3]]
]
value, path = alpha_beta(tree, True, float('-inf'), float('inf'))
print("\nRoot Value:", value)
print("Optimal Path:", path)
