class Solution:
    def countBits(self, n: int) -> List[int]:
        res = []
        for i in range(0, n+1):
            count = 0
            while i > 0:
                count += i & 1
                i >>= 1
            res.append(count)
        return res
        