class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []
        def search(i, cur_path):
            if sum(cur_path) == target:
                res.append(cur_path.copy())
                return
            
            if sum(cur_path) > target or i >=len(nums):
                return
            
            search(i, cur_path + [nums[i]])
            search(i+1, cur_path)
        search(0,[])
        return res
