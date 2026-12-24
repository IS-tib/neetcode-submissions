class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        charSet = set(s)
        max_length = 0
        for char in charSet:
            l = 0
            count = 0
            for r in range(len(s)):
                if s[r] == char:
                    count += 1
                if (r - l + 1) - count > k:
                    if s[l] == char:
                        count -= 1
                    l += 1
                max_length = max(max_length, r-l+1)
        return max_length
                    


                


        