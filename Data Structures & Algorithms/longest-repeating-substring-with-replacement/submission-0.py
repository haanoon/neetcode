class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        l = 0
        maxLen = maxfreq = 0
        freq = [0] * 26

        for r in range(len(s)):
            freq[ord(s[r]) - ord('A')] += 1
            maxfreq = max(maxfreq, freq[ord(s[r]) - ord('A')])

            if (r-l+1)-maxfreq > k:
                freq[ord(s[l]) - ord('A')] -= 1
                l += 1
            maxLen = max(maxLen, (r-l+1))
        return maxLen