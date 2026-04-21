from collections import deque

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def deleteNode(self, root: Optional[TreeNode], key: int) -> Optional[TreeNode]:
        if not root:
            return None
        dummy = TreeNode(0)
        dummy.left = root

        queue = deque([(root, dummy)])

        target_parent = None
        target_node = None

        while queue:
            itr, parent = queue.popleft()

            if itr.val == key:
                target_node = itr
                target_parent = parent
                break

            if key < itr.val and itr.left:
                queue.append((itr.left, itr))
            elif key > itr.val and itr.right:
                queue.append((itr.right, itr))

        if not target_node:
            return dummy.left

        if target_node.left and target_node.right:
            succ_parent = target_node
            succ = target_node.right
            while succ.left:
                succ_parent = succ
                succ = succ.left

            target_node.val = succ.val
            target_node = succ
            target_parent = succ_parent

        child = target_node.left if target_node.left else target_node.right

        if target_parent.left == target_node:
            target_parent.left = child
        else:
            target_parent.right = child

        return dummy.left

