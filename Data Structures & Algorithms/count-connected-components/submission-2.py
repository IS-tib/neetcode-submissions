class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        graph = []
        for i in range(n):
            graph.append([])
        for a, b in edges:
            graph[a].append(b)
            graph[b].append(a)
        visited = set()
        def dfs(node):
            visited.add(node)
            for neighbor in graph[node]:
                if neighbor not in visited:
                    dfs(neighbor)
        
        count = 0
        for i in range(n):
            if i not in visited:
                count += 1
                dfs(i)
        return count
                
            
        