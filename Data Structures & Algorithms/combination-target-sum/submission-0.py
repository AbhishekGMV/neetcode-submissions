class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        def dfs(i, curr, target, res):
            if target == 0:
                res.append(curr.copy())
                return
            if i == len(nums) or target < 0:
                return 
            curr.append(nums[i])
            dfs(i, curr, target-nums[i], res)
            curr.pop()
            dfs(i+1, curr, target, res)

        res = []
        dfs(0, [], target, res)
        return res
        
