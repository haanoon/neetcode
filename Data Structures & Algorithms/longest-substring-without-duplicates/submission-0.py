class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if not s:
            return 0
        c = set(s[0])
        l = 0
        maxlen = 1
        for r in range(1, len(s)):
            while s[r] in c:
                c.remove(s[l])
                l+=1
            c.add(s[r])
            maxlen = max(maxlen, r-l+1)
        return maxlen
