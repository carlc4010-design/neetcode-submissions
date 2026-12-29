class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end = False
        self.get = ""
class Trie:
    def __init__(self):
        self.root = TrieNode()
    def insert(self,word):
        cur = self.root
        for c in word:
            if c not in cur.children:
                cur.children[c] = TrieNode()
            cur =cur.children[c]
        cur.is_end = True
        cur.get = word
    def search(self,word):
        cur = self.root
        for c in word:
            if c not in cur.children:
                return False
            cur = cur.children[c]
            return cur.is_end
class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        m = len(board[0])
        n = len(board)
        myTrie = Trie()
        for c in words:
            myTrie.insert(c)
        res = []
        def dfs(node,i,j):
            #bundery:
            if node.is_end:
                res.append(node.get)
                node.is_end = False
            if i <0 or j < 0 or i >=n or j >=m:
                return 
            if board[i][j] not in node.children:
               return 
            tmp = board[i][j]
            board[i][j] = "#"
            nxt = node.children[tmp]
            top  = dfs(nxt,i-1,j) 
            bot  = dfs(nxt,i+1,j) 
            left = dfs(nxt,i,j-1) 
            right= dfs(nxt,i,j+1)
            board[i][j] = tmp
            if not nxt.children:
                del node.children[tmp]
        for i in range(n):
            for j in range(m):
                if board[i][j] in myTrie.root.children:
                    dfs(myTrie.root,i,j)
        return res


            