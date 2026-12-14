from collections import defaultdict

class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        seen = set()
        course_catalog = defaultdict(list)
        
        for crs, pre in prerequisites:
            course_catalog[crs].append(pre)

        def dfs(crs):
            if crs in seen: return False
            if crs not in course_catalog: return True

            seen.add(crs)
            for pre in course_catalog[crs]:
                if not dfs(pre): return False
            seen.remove(crs)
            course_catalog[crs] = []
            return True

        for course in range(numCourses):
            if not dfs(course): return False
        return True
