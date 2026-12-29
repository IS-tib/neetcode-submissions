class Solution:
    def minWindow(self, s: str, t: str) -> str:
        t_count = {}
        for i in t:
            if i not in t_count:
                t_count[i] = 1
            else:
                t_count[i] += 1
        window_count = {}
        l = 0
        min_length = float('inf')
        min_string = ""
        have = 0
        need = len(t_count)
        for r in range(len(s)):
            if s[r] not in window_count:
                window_count[s[r]] = 1
            else:
                window_count[s[r]] += 1
            if s[r] in t_count and window_count[s[r]] == t_count[s[r]]:
                have += 1
            while have == need:
                if len(s[l:r+1]) < min_length:
                    min_length = len(s[l:r+1])
                    min_string = s[l:r+1]
                window_count[s[l]] -= 1
                if s[l] in t_count and window_count[s[l]] < t_count[s[l]]:
                    have -= 1
                l += 1
        return min_string
            

        