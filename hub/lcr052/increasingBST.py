# Definition for a binary tree node.
# The code snippet you provided is a definition for a binary tree node in Python. It defines a class
# `TreeNode` with an `__init__` method that initializes a node with a value (`val`), a left child node
# (`left`), and a right child node (`right`). This structure is commonly used to represent nodes in a
# binary tree data structure.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def increasingBST(self, root: TreeNode) -> TreeNode:
        dummy = TreeNode(-1)
        cur = dummy
        stack = []
        while root or stack:
            while root:
                stack.append(root)
                root = root.left
            node = stack.pop()
            cur.right = node
            node.left = None
            cur = cur.right
            root = node.right
        return dummy.right