class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        adj = {c:set() for word in words for c in word}
        
        for i in range(len(words)-1):
            w1 = words[i]
            w2 = words[i+1]
            minLen = min(len(w1), len(w2))
            if len(w1) > len(w2) and w1[:minLen] == w2[:minLen]:
                return ""
            for j in range(minLen):
                if w1[j] != w2[j]:
                    adj[w1[j]].add(w2[j])
                    break
        indegree = {c:0 for word in words for c in word}
        for node in adj:
            for nb in adj[node]:
                indegree[nb] += 1
        print(indegree)
        
        q = deque()
        for char in indegree:
            if indegree[char] == 0:
                q.append(char)
        res = []
        while q:
            ch = q.popleft()
            res.append(ch)
            for nb in adj[ch]:
                indegree[nb] -= 1
                if indegree[nb] == 0:
                    q.append(nb)
        return "".join(res) if len(res) == len(adj) else ""
