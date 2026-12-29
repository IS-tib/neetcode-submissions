class Solution:
    def minWindow(self, s: str, t: str) -> str:
        t_count = {}
        for i in t:
            if i not in t_count:
                t_count[i] = 1
            else:
                t_count[i] += 1
        l = 0
        min_length = float('inf')
        min_string = ""
        have = 0
        need = len(t_count)
        for r in range(0, len(s)):
            if s[r] in t_count:
                t_count[s[r]] -= 1
                if t_count[s[r]] == 0:
                    have += 1
            while have == need:
                if len(s[l:r+1]) < min_length:
                    min_length = len(s[l:r+1])
                    min_string = s[l:r+1]
                if s[l] in t_count:
                    if t_count[s[l]] == 0:
                        have -= 1
                    t_count[s[l]] += 1
                l+=1
            
        return min_string
            

        