class Solution:
    def findClosestElements(self, arr: List[int], k: int, x: int) -> List[int]:
        heap = []
        for value in arr:
            diff = abs(x-value)
            heapq.heappush(heap, (-diff, -value))
            if(len(heap) > k):
                heapq.heappop(heap)
        res = []
        for diff, val in heap:
            res.append(-val)
        return sorted(res)