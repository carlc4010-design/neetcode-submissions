# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        q = deque()
        res = []
        if not root:
            return []
        q.append(root)
        while q:
            lvl = []
            for _ in range(len(q)):
                k = q.popleft()
                lvl.append(k.val)
                if k.left:
                    q.append(k.left)
                if k.right:
                    q.append(k.right)
            res.append(lvl)
        return res