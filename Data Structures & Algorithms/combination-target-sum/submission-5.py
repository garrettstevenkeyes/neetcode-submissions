class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []
        def dfs(curPath, i):
            curSum = sum(curPath)
            if curSum > target or i >= len(nums): return

            if curSum == target:
                res.append(curPath.copy())
                return 
            
            dfs(curPath + [nums[i]], i)
            dfs(curPath, i + 1)
        
        dfs([],0)
        return res


