from collections import deque

class Node:
    def __init__(self, L, R, n):
        self.left = L
        self.right = R
        self.value = n

def tree_by_levels(node):
    if not node:
        return []
    res = []
    queue = deque([node])

    while queue:
        itr = queue.popleft()
        res.append(itr.value)

        if itr.left:
            queue.append(itr.left)
        if itr.right:
            queue.append(itr.right)

    return res

