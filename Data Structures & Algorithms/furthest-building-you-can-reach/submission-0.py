from heapq import heappush, heappop
class Solution:
    def furthestBuilding(self, h: list[int], bricks: int, ladders: int) -> int:
        n = len(h)
        pq = []

        for i in range(n-1):
            diff = h[i+1] - h[i]
            if diff > 0:
                if ladders > len(pq):
                    heappush(pq, diff)
                else:
                    if not pq or pq[0] > diff:
                        bricks -= diff
                    else:
                        b = heappop(pq)
                        heappush(pq, diff)
                        bricks -= b
                    if bricks < 0:
                        return i
        return n-1