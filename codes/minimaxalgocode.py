import math

class Node:
    def __init__(self, value=None):
        self.value = value
        self.children = []
        self.minmax_value = None


def minimax(node, depth, maximizing_player=True,alpha=-math.inf,beta=math.inf):
    # terminal condition
    if depth == 0 or not node.children:
        node.minmax_value = node.value
        return node.value

    if maximizing_player:
        best = -math.inf

        for child in node.children:
            val = minimax(child, depth - 1, False,alpha,beta)
            best = max(best, val)
            alpha=max(alpha,best)
            if alpha>=beta:
                break
        node.minmax_value = best
        return best

    else:
        best = math.inf

        for child in node.children:
            val = minimax(child, depth - 1, True,alpha,beta)
            best = min(best, val)
            beta=min(beta,best)
            if beta<=alpha:
                break
        node.minmax_value = best
        return best


# -------------------------
# BUILD TREE (same as yours)
# -------------------------

root = Node('A')

n1 = Node('B')
n2 = Node('C')
root.children = [n1, n2]

n3 = Node('D')
n4 = Node('E')
n5 = Node('F')
n6 = Node('G')
n1.children = [n3, n4]
n2.children = [n5, n6]

n7 = Node(2)
n8 = Node(3)
n9 = Node(5)
n10 = Node(9)
n3.children = [n7, n8]
n4.children = [n9, n10]

n11 = Node(0)
n12 = Node(1)
n13 = Node(7)
n14 = Node(5)
n5.children = [n11, n12]
n6.children = [n13, n14]


# -------------------------
# RUN MINIMAX
# -------------------------

depth = 3
result = minimax(root, depth, True)

print("Minimax value at root:", result)