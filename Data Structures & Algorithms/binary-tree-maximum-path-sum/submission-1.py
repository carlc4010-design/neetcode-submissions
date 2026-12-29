# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from math import inf
class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        mymax = -inf
        count = 0
        def dfs(node):
            nonlocal mymax
            if not node:
                return 0
            left = dfs(node.left) 
            right = dfs(node.right)
            mymax = max(mymax,left+right+node.val)
            return max(0,left+node.val,right+node.val) 
        dfs(root)
        return mymax