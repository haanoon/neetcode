class Solution:
    def maxScore(self, cardPoints: list[int], k: int) -> int:
        n = len(cardPoints)
        l, r = k-1, n-1

        maxScore = currScore = sum(cardPoints[:k])

        for _ in range(k):
            currScore += (cardPoints[r] - cardPoints[l])

            maxScore = max(currScore, maxScore)

            l, r = l-1, r-1
        return maxScore