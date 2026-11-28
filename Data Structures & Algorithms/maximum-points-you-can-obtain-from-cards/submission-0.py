class Solution:
    def maxScore(self, cardPoints: list[int], k: int) -> int:
        n = len(cardPoints)
        top = k-1
        maxScore = score = sum(cardPoints[:k])
        for i in range(n-1, (n - (k%n) - 1), -1):
            print((n - (k%n)))
            score += cardPoints[i]
            score -= cardPoints[top]
            top -= 1
            maxScore = max(score, maxScore)
        return maxScore