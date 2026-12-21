class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        graph = defaultdict(list)
        for a, b in prerequisites:
            graph[a].append(b)
        visited = set()
        def dfs(node):
            if node in visited:
                return False
            if graph[node] == []:
                return True
            visited.add(node)
            for nb in graph[node]:
                if not dfs(nb):
                    return False
            visited.remove(node)
            graph[node] = []
            return True
        
        for i in range(numCourses):
            if not dfs(i):
                return False
        return True