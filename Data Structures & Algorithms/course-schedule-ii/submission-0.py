class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        adj = defaultdict(list)
        for src, dst in prerequisites:
            adj[src].append(dst)

        topSort = []
        visited = set()
        visiting = set()

        def dfs(src:int) -> bool:
            if src in visited:
                return True
            if src in visiting:
                return False
            
            visiting.add(src)
            for neighbor in adj[src]:
                if not dfs(neighbor):
                    return False
            
            visited.add(src)
            visiting.remove(src)
            topSort.append(src)
            return True
        
        for i in range(numCourses):
            if not dfs(i):
                return []
        return topSort