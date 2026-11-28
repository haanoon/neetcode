class Solution:
    def equalSubstring(self, s: str, t: str, maxCost: int) -> int:
        n = len(s)
        currCost = 0
        maxLen = 0
        start = 0
        for end in range(n):
            currCost += abs(ord(s[end]) - ord(t[end]))
            if currCost > maxCost:
                currCost -= abs(ord(s[start]) - ord(t[start]))
                start += 1
            maxLen = max(maxLen, (end-start+1))
        return maxLen