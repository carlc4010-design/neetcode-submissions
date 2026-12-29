# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        mymap = {val:key for key,val in enumerate(inorder)}
        def dfs(pre_l,pre_r,in_l,in_r):
            if pre_l > pre_r:
                return None
            mynode = TreeNode(preorder[pre_l])
            index = mymap[preorder[pre_l]] 
            gap = index - in_l 
            mynode.left = dfs(pre_l+1,pre_l+ gap,in_l,index-1)
            mynode.right = dfs(pre_l+gap+1,pre_r,index+1,in_r)
            return mynode
        n = len(preorder)
        root = dfs(0,n-1,0,n-1)
        return root