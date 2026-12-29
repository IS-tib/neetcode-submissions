class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        min_product = nums[0]
        max_product = nums[0]
        res = nums[0]
        for i in range(1, len(nums)):
            num = nums[i]
            if num < 0:
                min_product, max_product = max_product, min_product
            min_product = min(min_product * num, num)
            max_product = max(max_product * num, num)
            res = max(res, max_product)
        return res

        




        