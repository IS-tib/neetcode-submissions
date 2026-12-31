class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:

        res = []
        def dfs(start, total, curr):
            if total == target:
                res.append(list(curr))
                return
            for i in range(start, len(nums)):
                if total + nums[i] > target:
                    continue
                total += nums[i]
                curr.append(nums[i])
                dfs(i, total, curr)
                total -= nums[i]
                curr.pop()
        dfs(0, 0, [])
        return res


        