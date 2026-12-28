# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        # if not subRoot:
        #     return True
        # def same(node1,node2):
        #     if not node1 and not node2:
        #         return True
        #     if not node2 or not node1:
        #         return False
        #     if node2 and node1.val != node2.val:
        #         return False
        #     left = same(node1.left,node2.left)
        #     right= same(node1.right,node2.right)
        #     return left and right
        # q = deque()
        # q.append(root)
        # while q:
        #     k = q.popleft()
        #     if k.val == subRoot.val and same(k,subRoot):
        #         return True
        #     if k.left:
        #         q.append(k.left)
        #     if k.right:
        #         q.append(k.right)
        # return False     
        res1 = []
        res2 = []
        def dfs(node,res):
                if not node:
                    res += ",null"
                    return
                res += "," + str(node.val)
                dfs(node.left,res)
                dfs(node.right,res)
        dfs(root,res1)
        dfs(subRoot,res2)
        s1 = "".join(res1)
        s2 = "".join(res2)
        if s2 in s1:
            return True
        else:
            return False