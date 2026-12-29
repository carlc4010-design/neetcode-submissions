# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Codec:
    
    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:
        res = []
        def dfs(node):
            nonlocal res
            if not node:
                res.append("null") 
                return
            res.append(str(node.val))
            dfs(node.left)
            dfs(node.right)
            return
        dfs(root)
        s = ",".join(res)
        return s

    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:
        data = data.split(",")
        n = len(data)
        count = 0
        def dfs():
            nonlocal count
            if count >=n or data[count] == "null":    
                return
            mynode = TreeNode(int(data[count])) 
            count +=1
            mynode.left = dfs()
            count += 1
            mynode.right= dfs()
            return mynode
        return  dfs()