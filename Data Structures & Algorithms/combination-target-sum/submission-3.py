class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []
        def dfs(curPath, i):
            curTotal = sum(curPath)
            if curTotal == target:
                res.append(curPath.copy())
                return 
            
            if sum(curPath) > target or i >= len(nums):
                return 
            
            dfs(curPath + [nums[i]], i)
            dfs(curPath, i+1)
        dfs([],0)
        return res