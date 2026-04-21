from collections import deque

class Node:
    def __init__(self, data) -> None:
        self.data = data
        self.left = None
        self.right = None

# Pre-order traversal
def pre_order(node):
    if not node:
        return []
    stack = deque([node])
    res = []

    while stack:
        itr = stack.pop()
        res.append(itr.data)

        if itr.right:
            stack.append(itr.right)

        if itr.left:
            stack.append(itr.left)

    return res

# In-order traversal
def in_order(node):
    if not node:
        return []
    stack = deque()
    itr = node
    res = []

    while itr or stack:
        while itr:
            stack.append(itr)
            itr = itr.left
        itr = stack.pop()
        res.append(itr.data)
        itr = itr.right

    return res

   
# Post-order traversal
def post_order(node):
    if not node:
        return []
    stack = deque([node])
    res = deque()

    while stack:
        itr = stack.pop()
        res.appendleft(itr.data)

        if itr.left:
            stack.append(itr.left)

        if itr.right:
            stack.append(itr.right)

    return list(res)

    
