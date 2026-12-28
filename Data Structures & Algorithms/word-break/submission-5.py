class TrieNode:
    def __init__(self):
        self.children = {}
        self.isWord = False

    def addWord(self, word):
        curr = self
        for w in word:
            if w not in curr.children:
                curr.children[w] = TrieNode()
            curr = curr.children[w]
        curr.isWord = True
    
    def search(self, word, i, j):
        curr = self

        for idx in range(i, j+1):
            c = word[idx]
            if c not in curr.children:
                return False
            curr = curr.children[c]
        return curr.isWord

class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        trie = TrieNode()
        for word in wordDict:
            trie.addWord(word)
        
        dp = [False] * (len(s)+1)
        dp[len(s)] = True

        t = 0
        for w in wordDict:
            t = max(len(w), t)

        for i in range(len(s)-1, -1, -1):
            for j in range(i, min(len(s), i+t)):
                if trie.search(s, i, j):
                    dp[i] = dp[j+1]
                    if dp[i]:
                        break
        return dp[0]
