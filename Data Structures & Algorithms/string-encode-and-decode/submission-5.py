class Solution:

    def encode(self, strs: List[str]) -> str:
        if strs == []: return ""
        counts = []
        for i in strs:
            counts.append(len(i))

        result = ""
        for i in range(len(counts)):
            if (i != len(counts)-1):
                result += (str(counts[i]) + ",")
            else:
                result += (str(counts[i]) + "#") 
        for i in strs:
            result += i
        return result

    def decode(self, s: str) -> List[str]:
        if s == "": return []
        counts = []
        index = s.index("#")
        counts = s[:index].split(",")
        counts = [int(x) for x in counts]
        result = []
        curr = index+1
        for i in counts:
            res = ""
            for x in range(curr, curr+i):
                res += s[x]
            result.append(res)
            curr += i
        return result
        



