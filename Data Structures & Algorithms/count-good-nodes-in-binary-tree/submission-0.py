# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from math import inf
class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        count = 0
        def dfs(node,mymax):
            nonlocal count
            if not node:
                return count
            if node.val >= mymax:
                count += 1
            if node.val >= mymax:
                mymax = node.val
            dfs(node.left,mymax)  
            dfs(node.right,mymax) 
            return count
        return dfs(root,-inf)