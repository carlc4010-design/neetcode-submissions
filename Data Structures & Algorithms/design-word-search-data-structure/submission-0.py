class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end = False

class WordDictionary:

    def __init__(self):
        self.root = TrieNode()

    def addWord(self, word: str) -> None:
        cur = self.root
        for c in word:
            if c not in cur.children:
                cur.children[c] = TrieNode()
            cur = cur.children[c]
        cur.is_end = True

    def search(self, word: str) -> bool:
        q = deque()
        cur = self.root
        i = 0
        q.append(cur)        
        while q:
            for _ in range(len(q)):
                cur = q.popleft()
                if word[i] == ".":
                    for c in cur.children:
                        if i == len(word) - 1:
                           if cur.children[c].is_end:
                            return True 
                        else:
                            q.append(cur.children[c])
                else:
                    if word[i] in cur.children:
                        node = cur.children[word[i]]
                        if i == len(word) - 1: 
                            if node.is_end:
                                return True
                        else:
                            q.append(node)
            i +=1   
        return False
            
            
       