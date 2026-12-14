from collections import defaultdict

class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        seen = set()
        course_catalog = defaultdict(list)
        visited = set()
        res = []
        for crs, pre in prerequisites:
            course_catalog[crs].append(pre)

        def dfs(crs):
            if crs in seen: return True
            if crs in visited: return False

            visited.add(crs)
            for pre in course_catalog[crs]:
                if not dfs(pre): return False

            visited.remove(crs)
            seen.add(crs)
            res.append(crs)

            return True

        for course in range(numCourses):
            if not dfs(course): return []

        return res

