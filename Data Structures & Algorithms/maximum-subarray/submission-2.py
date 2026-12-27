class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        max_sum = -1000000000
        curr = 0
        for num in nums:
            if num > curr:
                curr = max(num, num + curr)
            else:
                curr += num
            max_sum = max(max_sum, curr)
        return max_sum
            

            
