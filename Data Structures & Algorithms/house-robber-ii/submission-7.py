class Solution:
    def rob(self, nums: List[int]) -> int:
        def robbing(num_list):
            if len(num_list) == 1:
                return num_list[0]
            dp = [0] * len(num_list)
            dp[0] = num_list[0]
            dp[1] = max(num_list[0], num_list[1])
            for i in range(2, len(num_list)):
                dp[i] = max(dp[i-2]+num_list[i], dp[i-1])
            return dp[len(num_list)-1]
        if len(nums) == 1:
            return nums[0]
        return max(robbing(nums[1:]), robbing(nums[:-1]))