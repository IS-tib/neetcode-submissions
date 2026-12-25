class Solution:
    def longestPalindrome(self, s: str) -> str:
        max_length = 0
        max_pali = ""
        for i in range(len(s)):
            #even
            l = i
            r = i
            while l >= 0 and r < len(s) and s[l] == s[r]:
                if r-l+1 > max_length:
                    max_length = r-l+1
                    max_pali = s[l:r+1]
                l -= 1
                r += 1
            l, r = i, i+1
            while l >= 0 and r < len(s) and s[l] == s[r]:
                if r-l+1 > max_length:
                    max_length = r-l+1
                    max_pali = s[l:r+1]
                l-=1
                r+=1
        return max_pali

        
            
            

        
       
        