# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from math import inf
class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        mymin,mymax = -inf, inf
        def dfs(node,mymin,mymax):
            if not node:
                return True
            if mymin <node.val< mymax:
                left = dfs(node.left,mymin,node.val)
                right= dfs(node.right,node.val,mymax)
                return left and right
            else:
                return False
        return dfs(root,mymin,mymax)