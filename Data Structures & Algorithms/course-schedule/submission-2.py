class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        graph = []
        for i in range(numCourses):
            graph.append([])
        for a, b in prerequisites:
            graph[b].append(a)
        visited = set()
        visiting = set()
        def dfs(course):
            if course in visiting:
                return False
            if course in visited:
                return True
            visiting.add(course)
            for neighbor in graph[course]:
                if not dfs(neighbor):
                    return False
            visiting.remove(course)
            visited.add(course)
            return True
        for i in range(numCourses):
            if not dfs(i):
                return False
        return True


        

            
        
        